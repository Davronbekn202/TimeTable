import calendar
from .models import BaseModel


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
                    <span class="group">{event.group_name}</span><br>
                    <span class="name">{event.name}</span><br>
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
        events = BaseModel.objects.filter(
            start__year=self.year,
            start__month=self.month,
            course=self.course
        )

        cal = f'<table class="calendar">\n'
        cal += f'{self.formatmonthname(self.year, self.month, withyear=True)}'
        cal += f'{self.formatweekheader()}'

        for week in self.monthdays2calendar(self.year, self.month):
            cal += self.formatweek(week, events)

        cal += '</table>'
        return cal