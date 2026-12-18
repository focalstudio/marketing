"""Breeze: 19 s, synthesised wind + chimes. Prompt and intent: breeze.md.

Beats: 0-3.4 hook over a goat sitting in the meadow, 1-11 a 25:00 timer runs while a gust blows leaves across the meadow and a
sheep, a goose and a chicken arrive, one after another, and settle near the goat, 11.4-14.6 payoff, 15.5-19 end card. Appart
storyboard. Positions are 1080x1920 pixels. "{app}" stands for the app's name (core.load fills it in).
"""

DUR = 19.0
END = 15.5

BOARD = dict(
    dur=DUR,
    audio=dict(gust=4.6, chimes=[(5.4, 523), (7.6, 659), (9.8, 784), (11.4, 988), (END + 0.45, 659), (END + 0.65, 988)]),
    scenes=[
        dict(
            name="meadow", start=0.0, kind="world",
            timer=dict(x=540, y=700, size=120, run=(1.0, 11.0), from_=25 * 60, fade=(0.3, 0.9)),
            leaves=dict(n=10, start=4.6, stagger=0.2, dur=3.0),
            hero=dict(kind="goat", x=540, y=1560, scale=1.1, bob=0.02, shadow=(360, 58, 70)),
            cast=dict(
                sheep=dict(kind="sheep", x0=-300, x1=170, y=1500, enter=5.0, dur=2.6, scale=1.0, shadow=(340, 56, 70)),
                goose=dict(kind="goose", x0=1380, x1=900, y=1580, enter=7.2, dur=2.4, scale=0.9, flip=True,
                           shadow=(300, 50, 70)),
                chicken=dict(kind="chicken", x0=-250, x1=330, y=1750, enter=9.4, dur=2.2, scale=0.65, shadow=(220, 44, 70)),
            ),
            text=[
                dict(show=(0, 3.4), fade_out=(2.9, 3.3), lines=[
                    dict(s="Watch the leaves.", y=330, size=124, pop=(0.2, 0.8)),
                    dict(s="Not the feed.", y=480, size=124, pop=(1.0, 1.6)),
                ]),
                dict(show=(11.4, 15.0), fade_in=(11.4, 12.0), fade_out=(14.7, 15.0), lines=[
                    dict(s="Slow down.", y=300, size=116, rise=(11.4, 12.0), dy=24),
                    dict(s="The wind will wait.", y=440, size=104, rise=(11.6, 12.2), dy=24),
                ]),
            ],
        ),
        dict(
            name="end", start=END, kind="end", enter=dict(until=END + 0.4, hold=END - 0.01),
            mascot=dict(kind="goat", x=540, y=1800, scale=1.0),
            icon=dict(size=320, y=760, pop=(0.25, 0.95), bob=8),
            text=[dict(lines=[
                dict(s="{app}", y=1040, size=124, fill="ink", plain=True, fade=(0.9, 1.5)),
                dict(s="Free on iOS.", y=1190, size=80, fill="sage", plain=True, fade=(1.3, 1.9)),
            ])],
        ),
    ],
)

OVERRIDES = {}
