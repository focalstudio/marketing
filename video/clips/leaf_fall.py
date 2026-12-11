"""Leaf fall: 18 s, synthesised wind + chimes. Prompt and intent: leaf_fall.md.

Beats: 0-3 hook, 1-10 a 25:00 timer runs while a squirrel sits under a gust of falling leaves, a hedgehog pops up beside
it and a goat wanders in, 10.4-13.6 payoff, 14.5-18 end card. Appart storyboard. Positions are 1080x1920 pixels.
"{app}" stands for the app's name (core.load fills it in).
"""

DUR = 18.0
END = 14.5

BOARD = dict(
    dur=DUR,
    audio=dict(gust=3.6, chimes=[(5.6, 523), (7.8, 659), (10.0, 784), (10.4, 988), (END + 0.45, 659), (END + 0.65, 988)]),
    scenes=[
        dict(
            name="meadow", start=0.0, kind="world",
            timer=dict(x=540, y=700, size=120, run=(1.0, 10.0), from_=25 * 60, fade=(0.3, 0.9)),
            leaves=dict(n=14, start=2.0, stagger=0.4, dur=3.2),
            hero=dict(kind="squirrel", x=540, y=1560, scale=1.1, bob=0.02, shadow=(320, 54, 70)),
            cast=dict(
                hedgehog=dict(kind="hedgehog", motion="pop", enter=5.4, x=250, y=1740, scale=0.7, bob=0.02,
                              shadow=(230, 42, 70)),
                goat=dict(kind="goat", x0=1380, x1=860, y=1620, enter=7.4, dur=2.6, scale=0.95, flip=True,
                          shadow=(340, 56, 70)),
            ),
            text=[
                dict(show=(0, 3.4), fade_out=(2.9, 3.3), lines=[
                    dict(s="Autumn", y=330, size=140, pop=(0.2, 0.8)),
                    dict(s="focus.", y=490, size=140, pop=(1.0, 1.6)),
                ]),
                dict(show=(10.4, 14.2), fade_in=(10.4, 11.0), fade_out=(13.9, 14.2), lines=[
                    dict(s="Let the leaves fall.", y=300, size=100, rise=(10.4, 11.0), dy=24),
                    dict(s="You stay put.", y=430, size=100, rise=(10.6, 11.2), dy=24),
                ]),
            ],
        ),
        dict(
            name="end", start=END, kind="end", enter=dict(until=END + 0.4, hold=END - 0.01),
            mascot=dict(kind="squirrel", x=540, y=1800, scale=1.0),
            icon=dict(size=320, y=760, pop=(0.25, 0.95), bob=8),
            text=[dict(lines=[
                dict(s="{app}", y=1040, size=124, fill="ink", plain=True, fade=(0.9, 1.5)),
                dict(s="Free on iOS.", y=1190, size=80, fill="sage", plain=True, fade=(1.3, 1.9)),
            ])],
        ),
    ],
)

OVERRIDES = {}
