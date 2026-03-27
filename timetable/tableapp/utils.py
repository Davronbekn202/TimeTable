import calendar
from .models import Attendance


class Calendar(calendar.HTMLCalendar):

    def __init__(self, year=None, month=None, course=None):
        self.year = year
        self.month = month
        self.course = course
        super().__init__()

    def formatday(self, day, events):
        if day == 0:
            return '<td></td>'

        events_per_day = events.filter(start__day=day)
        d = ''

        for event in events_per_day:
            d += f'''
            <li>
                <div class="event-box">
                    <span class="group">{event.student.group.group_name}</span><br>
                    <span class="name">{event.student.name}</span><br>
                    <small>{event.start.strftime("%H:%M")} - {event.end.strftime("%H:%M")}</small>
                </div>
            </li>
            '''

        if events_per_day.exists():
            return f"<td class='has-event'><span class='date'>{day}</span><ul>{d}</ul></td>"

        return f"<td><span class='date'>{day}</span></td>"

    def formatweek(self, theweek, events):
        week = ''
        for d, weekday in theweek:
            week += self.formatday(d, events)
        return f'<tr>{week}</tr>'

    def formatmonth(self, withyear=True):

        events = Attendance.objects.filter(
            start__year=self.year,
            start__month=self.month,
            student__group__course=self.course
        )

        cal = '<table class="calendar">'
        cal += self.formatmonthname(self.year, self.month, withyear=withyear)
        cal += self.formatweekheader()

        for week in self.monthdays2calendar(self.year, self.month):
            cal += self.formatweek(week, events)

        cal += '</table>'
        return cal
