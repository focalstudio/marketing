"""Wind down: 17 s, synthesised wind + chimes. Prompt and intent: wind_down.md.

Beats: 0-3.4 hook over a bright meadow, 0.8-7 one last 25:00 session runs down while the light turns to evening, 5.5-10.6
three friends walk in one by one and settle beside the hero, 9.6-13.2 payoff, 13.6-17 end card. Appart storyboard;
VARIANTS swap the cast. Positions are 1080x1920 pixels. "{app}" stands for the app's name (core.load fills it in).
"""

DUR = 17.0
END = 13.6

BOARD = dict(
    dur=DUR,
    audio=dict(gust=5.0, chimes=[(7.0, 523), (8.4, 659), (9.6, 784), (10.6, 988), (END + 0.45, 659), (END + 0.65, 988)]),
    scenes=[
        dict(
            name="meadow", start=0.0, kind="world",
            sky=dict(dusk=(1.0, 8.0), horizon=1000),
            timer=dict(x=540, y=700, size=120, runs=[(0.8, 7.0)], from_=25 * 60, fade=(0.3, 0.8)),
            hero=dict(kind="rabbit", x=540, y=1560, scale=1.2, shadow=(360, 58, 70)),
            cast=dict(
                a=dict(kind="sheep", x0=-300, x1=250, y=1700, scale=0.95, enter=7.0, dur=2.2, shadow=(320, 52, 70)),
                b=dict(kind="goat", x0=1380, x1=830, y=1660, scale=0.95, enter=8.2, dur=2.2, flip=True, shadow=(320, 52, 70)),
                c=dict(kind="goose", x0=-300, x1=410, y=1790, scale=0.7, enter=9.0, dur=1.6, shadow=(240, 44, 70)),
            ),
            text=[
                dict(show=(0, 3.6), fade_out=(3.1, 3.5), lines=[
                    dict(s="One last", y=330, size=132, pop=(0.2, 0.8)),
                    dict(s="session.", y=490, size=132, pop=(1.0, 1.6)),
                ]),
                dict(show=(9.6, 13.3), fade_in=(9.6, 10.2), fade_out=(13.0, 13.3), lines=[
                    dict(s="Then everyone", y=300, size=108, rise=(9.6, 10.2), dy=24),
                    dict(s="heads home.", y=430, size=108, rise=(9.8, 10.4), dy=24),
                ]),
            ],
        ),
        dict(
            name="end", start=END, kind="end", enter=dict(until=END + 0.4, hold=END - 0.01),
            mascot=dict(kind="rabbit", x=540, y=1800, scale=1.0),
            icon=dict(size=320, y=760, pop=(0.25, 0.95), bob=8),
            text=[dict(lines=[
                dict(s="{app}", y=1040, size=124, fill="ink", plain=True, fade=(0.9, 1.5)),
                dict(s="Free on iOS.", y=1190, size=80, fill="sage", plain=True, fade=(1.3, 1.9)),
            ])],
        ),
    ],
)

OVERRIDES = {}


def cast(a, b, c):
    return dict(meadow=dict(cast=dict(a=dict(kind=a), b=dict(kind=b), c=dict(kind=c))))


VARIANTS = {  # the first is the base cast; each is its own post
    "farm": {},
    "woodland": cast("squirrel", "deer", "mouse"),
}
