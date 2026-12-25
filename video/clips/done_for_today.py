"""Done for today: 18 s, synthesised wind + chimes. Prompt and intent: done_for_today.md.

Beats: 0-3 hook, 0.6-6.4 a counter goes Session 1 -> 4 as the day goes by, a neighbour pops in with each session, 6.6-11 the light turns to dusk, 10.6-14 payoff, 14.6-18 end card. Appart storyboard. Positions are 1080x1920 pixels.
"{app}" stands for the app's name (core.load fills it in).
"""

DUR = 18.0
END = 14.6
SESSIONS = [0.6, 2.4, 4.2, 6.0]  # when the counter reads Session 1 .. 4

BOARD = dict(
    dur=DUR,
    audio=dict(gust=7.0, chimes=[(SESSIONS[1], 523), (SESSIONS[2], 587), (SESSIONS[3], 659), (10.6, 784),
                                 (END + 0.45, 659), (END + 0.65, 988)]),
    scenes=[
        dict(
            name="meadow", start=0.0, kind="world",
            sky=dict(dusk=(6.6, 11.0), horizon=1000),
            counter=dict(x=540, y=780, size=110, steps=[(t, f"Session {i + 1}/4") for i, t in enumerate(SESSIONS)]),
            hero=dict(kind="rabbit", x=540, y=1500, scale=1.2, bob=0.02, shadow=(380, 60, 70)),
            cast=dict(
                deer=dict(kind="deer", motion="pop", enter=SESSIONS[1], x=200, y=1620, scale=1.0, bob=0.02, shadow=(320, 52, 70)),
                hedgehog=dict(kind="hedgehog", motion="pop", enter=SESSIONS[2], x=860, y=1740, scale=0.65, flip=True, bob=0.02,
                              shadow=(220, 40, 70)),
                duck=dict(kind="duck", motion="pop", enter=SESSIONS[3], x=330, y=1770, scale=0.65, bob=0.02, shadow=(200, 38, 70)),
            ),
            text=[
                dict(show=(0, 3.4), fade_out=(2.9, 3.3), lines=[
                    dict(s="Four sessions.", y=330, size=128, pop=(0.2, 0.8)),
                    dict(s="That's a day.", y=490, size=128, pop=(1.1, 1.7)),
                ]),
                dict(show=(10.6, 14.2), fade_in=(10.6, 11.2), fade_out=(13.9, 14.2), lines=[
                    dict(s="Done for today.", y=300, size=112, rise=(10.6, 11.2), dy=24),
                    dict(s="Close the app.", y=430, size=112, rise=(10.8, 11.4), dy=24),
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
