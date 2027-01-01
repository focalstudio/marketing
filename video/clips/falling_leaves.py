"""Falling leaves: 19 s, synthesised wind + chimes. Prompt and intent: falling_leaves.md.

Beats: 0-3 hook, 1-11 a 25:00 timer runs while leaves drift down over a goose, and a sheep, a goat and a chicken come to
sit in the fallen leaves beside it, 11.2-14.4 payoff, 15.2-19 end card. Appart storyboard. Positions are 1080x1920 pixels.
"{app}" stands for the app's name (core.load fills it in).
"""

DUR = 19.0
END = 15.2

BOARD = dict(
    dur=DUR,
    audio=dict(gust=2.0, chimes=[(4.2, 523), (6.6, 659), (8.8, 784), (11.2, 988), (END + 0.45, 659), (END + 0.65, 988)]),
    scenes=[
        dict(
            name="meadow", start=0.0, kind="world",
            timer=dict(x=540, y=700, size=120, run=(1.0, 11.0), from_=25 * 60, fade=(0.3, 0.9)),
            leaves=dict(n=14, start=1.2, stagger=0.5, dur=3.2),
            hero=dict(kind="goose", x=540, y=1560, scale=1.0, bob=0.02, shadow=(340, 56, 70)),
            cast=dict(
                sheep=dict(kind="sheep", x0=-300, x1=200, y=1640, enter=3.0, dur=2.6, scale=0.95, shadow=(340, 56, 70)),
                goat=dict(kind="goat", x0=1380, x1=880, y=1600, enter=5.4, dur=2.6, scale=0.95, flip=True,
                          shadow=(320, 54, 70)),
                chicken=dict(kind="chicken", motion="pop", enter=8.0, x=700, y=1760, scale=0.6, bob=0.02,
                             shadow=(200, 38, 70)),
            ),
            text=[
                dict(show=(0, 3.4), fade_out=(2.9, 3.3), lines=[
                    dict(s="Let it fall.", y=330, size=140, pop=(0.2, 0.8)),
                ]),
                dict(show=(11.2, 14.9), fade_in=(11.2, 11.8), fade_out=(14.6, 14.9), lines=[
                    dict(s="Nothing to", y=300, size=112, rise=(11.2, 11.8), dy=24),
                    dict(s="catch up on.", y=430, size=112, rise=(11.4, 12.0), dy=24),
                ]),
            ],
        ),
        dict(
            name="end", start=END, kind="end", enter=dict(until=END + 0.4, hold=END - 0.01),
            mascot=dict(kind="goose", x=540, y=1800, scale=1.0),
            icon=dict(size=320, y=760, pop=(0.25, 0.95), bob=8),
            text=[dict(lines=[
                dict(s="{app}", y=1040, size=124, fill="ink", plain=True, fade=(0.9, 1.5)),
                dict(s="Free on iOS.", y=1190, size=80, fill="sage", plain=True, fade=(1.3, 1.9)),
            ])],
        ),
    ],
)

OVERRIDES = {}
