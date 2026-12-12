"""Lesson videos for each week: week -> [(title shown, YouTube video id)].

Each video was picked from YouTube search results for that week's topic.
"""

P = {
    1: [
        ('FL Studio – Complete Beginner Basics Tutorial', 'pDIsEZsalAo'),
        ('FL Studio: lose the crackling and set your buffer size', '_w_GzroWVFU'),
    ],
    2: [
        ("How to use the Piano Roll in FL Studio 24 (beginner's tutorial)", 'mAp5BFJ8Bqk'),
        ('How to route channels in the mixer (FL Studio)', 'Tq69LLsqTr8'),
        ('FL Studio: setting up the mixer with routing and busses', 'gjgrAvGOp30'),
    ],
    3: [
        ('Frequency ranges explained: from sub bass to brilliance', 'K5Ek_yszvEM'),
    ],
    4: [
        ('Learn the basics of drum programming for your beats', 'Bu1WNw9d_vw'),
        ('How to program drum grooves', '23qiThX93bE'),
    ],
    5: [
        ('How to arrange EDM / song structure (beginner producer tutorial)', 'PZo90DhKqgk'),
        ('Hit song structure arrangement in dance music, part 1', 'L5j67gjMfZg'),
    ],
    6: [
        ('The evolution of synthwave: a history', 'C_yQxI-H_iQ'),
        ('The evolution of phonk / Memphis rap (1989–2022)', 'dF_-ki2FsII'),
        ('The history and evolution of phonk', 'F5VYVy9Hf4E'),
    ],
    7: [
        ('Andrew Huang – Learn music theory in half an hour', 'rgaTLrZGlk0'),
        ('Music theory in 16 minutes', '_eKTOMhpy2w'),
    ],
    8: [
        ('Find the key of any song in 30 seconds (by ear)', 'lYtZxy-bqNY'),
        ("How to find the key of any song (even when it doesn't end on Do)", 'hKHFT58PNN0'),
    ],
    9: [
        ('Understanding the minor modes', 'wSVNvWIug-E'),
        ('Making music with the harmonic minor scale', 'C-zzrd-NK88'),
    ],
    10: [
        ('The complete guide to chords', 'XyVRVQiHz4k'),
        ('Understanding 7th chords: every chord family', 'Gy3q6K7In7k'),
        ('Add chords vs sus chords', 'sCN1ekEcs9U'),
    ],
    11: [
        ('Chord voicings: open, closed, inversions', 'v4ZybJHE550'),
        ('Voice leading and chord inversions', '9nP80gwoOjA'),
        ('Use this technique for pro chord progressions', 'Z6fxvQ2h6Hg'),
    ],
    12: [
        ('David Bennett – 7 super common chord progressions and why they work', 'Vyc8lezaa9g'),
        ('David Bennett – When did the Axis progression become so popular?', 'U8ImkF7FMPw'),
    ],
    13: [
        ('The borrowed chord trick pros use for luscious harmony', 'FADGUTks2SM'),
        ('Modal interchange: borrowed chords and parallel modes explained', '14gBV0Ni-DY'),
    ],
    14: [
        ('How to make better basslines for EDM', 'EIzeGBhHhSs'),
        ('Write bass lines for dance music (Oliver Heldens, Calvin Harris style)', 'CL9v9y9LOeU'),
        ('How to make counter melodies', 'ioDiMjxAvhI'),
    ],
    15: [
        ('Learn the basics of music transcription in under 20 minutes', 'WF4s8txqDYA'),
        ('Melodic ear training', 'fWgEyIdqPKE'),
    ],
    16: [
        ('Syncopation: the key to groovy rhythms', 'Drs_uqFG-to'),
        ('How to use syncopation to write better rhythms', 'sr3wspRMkMw'),
        ('These key changes take great songs to another level', 'PIiX9cAjjxg'),
    ],
    17: [
        ('What makes a melody catchy?', 'nxXh8PU4KkI'),
        ('How to write a hook: catchy melodies explained', 'pF2Saxg6LQc'),
        ('3 simple rules for catchy melodies every time', 'rXJka9Rb0Bo'),
    ],
    18: [
        ('Melody for composers, part 1: how to write a strong motif', '5m_M6DMHnKo'),
        ('Melody for composers, part 2: developing motifs', 'qhpPuvmZqf0'),
        ('How to write a melody using melodic manipulation', 'zY5eiqfSzj8'),
    ],
    19: [
        ('How to write a great melody (over chords)', 'jA7gdz56LtY'),
        ('Writing a melody over a chord progression', 'BVuZp5gZCgA'),
    ],
    20: [
        ('Chorus vs hook (songwriting 101)', 'RWk7wcluXs0'),
        ('What is a post-chorus in pop songwriting?', 'ewGpXOLdIfU'),
        ('How to write stronger hooks', 'y4dmYFYe8hs'),
    ],
    21: [
        ("Max Martin's secret weapon: the same melody in verse and chorus", 'MaF6PhMvJ_4'),
        ("Melodic previews: a staple of Max Martin's melodic math", 'SIHLRYcHwtk'),
        ('Melodic math: stacking hooks', 'NVsMXRhhYps'),
    ],
    22: [
        ('From humming to demo: the voice memo songwriting technique', 'fB1iafmv3sM'),
        ('How to write melodies from humming and mumbling (FL Studio)', 'YmSZRDT9kVs'),
        ('How to turn a voice memo into a finished song', 'GcqzV09TicE'),
    ],
    23: [
        ('Free Vital synth – full tutorial', '7qQX6YGBQEA'),
        ('Synthesis 101: intro to synthesizers and sound design', '9fD2JFO_sBE'),
    ],
    24: [
        ('Oscillators, filters, envelopes', 'MHUApMHV1AA'),
        ('Learn Vital, lesson 2: filters and modulation', '5KnPzdulawg'),
    ],
    25: [
        ('Sound design theory: LFO and envelope explained', 'UxGswh6XLto'),
        ('Synthesis with Vital: LFOs (free course, unit 6)', 'xI-n7fmWJrw'),
    ],
    26: [
        ("No more muddy supersaws – here's how", 'Ho5348u2C-U'),
        ('Future bass chords in Vital', 'z-Q8Tld7M5Y'),
        ('Sound like Illenium, Flume, Louis The Child (future bass tutorial)', '8zH7Hl4BPd4'),
        ('How to make supersaws in Vital (melodic dubstep and EDM)', 'aNxYsQ1s1HY'),
    ],
    27: [
        ('How to make the Alan Walker Faded lead in Vital', 'khP9_hiA_Fg'),
        ('How to make Alan Walker-style leads (FL plugins only)', '2etsVy_8mmE'),
    ],
    28: [
        ('How to sound design retro wave synths (using Vital)', 'XtzP29qhk9U'),
        ('Create fat, warm pads in Vital for free', 'jjRuyHZutWw'),
    ],
    29: [
        ('Short introduction to FM synthesis in 3 minutes', '_4g1Y3HNPF8'),
        ('Understanding FM synthesis on Dexed (DX7 style)', 'Ih8xaX9XXyM'),
        ('How to learn Dexed: FM synthesis', 'S_MJl6Vrcn8'),
    ],
    30: [
        ('How to make an 808 bass in FL Studio', '6gviQyYPZOw'),
        ('Easy distorted 808s / bass (FL Studio)', '4_IFiwVp3cM'),
        ('How to tune your 808s and sub bass in FL Studio', 'fEYWd9tcTJ0'),
    ],
    31: [
        ('How to make riser and impact effects', '62unr1c2KBc'),
        ('How to sound design complex risers (using Vital)', 'M7fEMi8VSy4'),
        ('How to make vocal chops in 3 different ways', 'tT7Pmnchi7s'),
    ],
    32: [
        ('How to find your signature sound – and why some artists never do', 'sXEhGalIk1w'),
        ('Make your productions unique with resampling', '6hajjS0dXzo'),
        ('Sound design generators and resampling', 'C6YKpuroFUw'),
    ],
    33: [
        ('How to layer your kicks and snares (future bass tutorial)', 'ytKkheSgp1Y'),
        ('How to layer kick drums like a pro', 'mIT6Eo8H_D0'),
        ('Snare drum layering', 'FMQc4zp_vPY'),
    ],
    34: [
        ('Future bass drums: building drum grooves', 'OZ5H2zgcFuU'),
        ('5 amazing snare roll patterns', 'eihrL7SdgaA'),
        ('How to make a snare roll build-up', 'FhFYdBnMt3k'),
    ],
    35: [
        ('How to create an 80s synthwave snare (gated reverb)', 'GMnFCvOWoLc'),
        ('How to make awesome synthwave / 80s drums', 'e2cJKGXHNKM'),
        ('5 tricks for big 80s drum sounds', 'V1gZyddclpk'),
        ('How to make phonk beats in FL Studio', 'i_9HoBnnVuk'),
        ('How to make drift phonk', '7MHmQ7nTO3A'),
    ],
    36: [
        ('How to humanize your drums with swing and groove templates (FL Studio)', 'GfIGArKNrK0'),
        ('Turn boring drum hits into a groove with ghost notes', '8KI0JPoESpo'),
    ],
    37: [
        ('How to chop samples using Slicex and Fruity Slicer', 'JyP2jWARRgs'),
        ('3 easy ways to chop a sample in FL Studio', 'HMvOKg5MGCc'),
        ('Legally sample music (the easy way)', 'GTu7NwOhw8U'),
        ('How to clear samples in your songs', 'DDHiMErwuAk'),
    ],
    38: [
        ('3 rules to make better EDM (arrangement tips)', 'Jj1DidU6oMw'),
    ],
    39: [
        ('How to create tension in the build-up and make the drop bigger', 'Yed15R8TVAs'),
        ('How to make an effective EDM build-up (riser) and drop – FL Studio', 'BTg9klDg3AU'),
        ('Breakdown to build-up: perfecting drop transitions', 'uRJiTozjHV4'),
    ],
    40: [
        ('Finish tracks quickly with subtractive arrangement', 'XO2KmhI7onc'),
        ('Subtractive song arrangement: building a song with loops and mutes', '5a_6qakL0vo'),
        ('Making a song from a loop without boring everyone', 'Vpms3uaSAZI'),
    ],
    41: [
        ('FL Studio: how to do sidechain compression (best method)', '0XsTL59JDb8'),
        ('Sidechain compression in FL Studio: the pumping effect', 'QmUKuSHv7_M'),
    ],
    42: [
        ('Transitions with risers, impacts, cymbals and drum rolls', 'EHJx3uVtHdc'),
        ('5 ways to make seamless transitions: fills, risers, FX', 'P9UfV7qfeL8'),
    ],
    43: [
        ('Why does TikTok speed up music?', 'Am93vwWIhfE'),
        ('How to make a sped-up version of your song', 'Jt9sfBQlwpo'),
    ],
    44: [
        ('How to finish your EDM song: patterns, arrangement, FX and pro tricks', 'E-4Zh4_OsjM'),
    ],
    45: [
        ('In The Mix – Gain staging: the 3 rules you need to know', 'pinNLBnBRe8'),
        ('Gain staging is important, but it can be quick and easy', 'xCfahEToTjY'),
    ],
    46: [
        ('EQ explained for producers: frequency spectrum, clean mixes and masking', '1nzpBn5BntQ'),
        ('Dan Worrall – FabFilter Pro-Q: advanced EQ techniques', 'p_-PjWts3nI'),
    ],
    47: [
        ('Dan Worrall – Downward compression', 'O1Qz_libwBk'),
        ('Dan Worrall – Parallel compression', 'CDX4OQwrcsU'),
        ('Dan Worrall – Upward compression', '8z4X8WZv33s'),
    ],
    48: [
        ('How to mix perfect kick and bass in 6 minutes (any genre)', 'TMM0UfTMwks'),
        ('Mixing low end: ultimate guide for loud, balanced kick and bass', 'KFIBDEAxkHU'),
        ('Produce Like A Pro – Kick and bass low-end mixing tricks', '8vG1-FMtOTs'),
    ],
    49: [
        ('Creating a sense of depth with reverb and delay', 'FxQTjDziC24'),
        ('How to use reverb and delay in FL Studio (depth without mud)', 'iRYj26jKcNA'),
        ('Why your delay and reverb sound messy', 'IuyhqgM3t0k'),
    ],
    50: [
        ('Mixing with saturation: why you need it', '6sVUYESg_Os'),
        ("Don't ruin your mix with stereo imaging (mid/side EQ)", 'Yav-SUCy8OI'),
        ('Mono-compatible stereo technique (FL Studio)', '4DAx8WULvJM'),
    ],
    51: [
        ('Producing an EDM drop, start to finish', 'o5tovCGo8DM'),
        ('How to create and layer saw chords (EDM drop, part 1)', 'pGxoQ1rr7j0'),
        ('How to layer EDM chords', 'TdjFmDOVaD4'),
    ],
    52: [
        ('14 mixing tips I wish I knew when I started', 'buBH3aPBQ5k'),
        ('The ultimate guide to headphone-only mixing', '6_sqQhs52qY'),
        ('Mixing with headphones – Andrew Scheps and Fab Dupont', 's4YuXNTCU2Y'),
    ],
    53: [
        ('How to mix and master an EDM song from start to finish (Andrew Aurora)', '7zG13x9vAGQ'),
        ('Mixing a song from start to finish', '44dTIun58hk'),
        ('5 beginner mixing mistakes that are ruining your tracks', 'pAiHp84LuwY'),
        ('10 mixing mistakes beginners should avoid', 'TBPp7oJuBuo'),
    ],
    54: [
        ('Elevate your songwriting: the title method', 'Px1UBxerUK4'),
        ('How to write a song start to finish: a repeatable process', 'FBknUU6YCPM'),
        ('How to choose a song title and build your lyrics around it', 'b9fTq2e9wro'),
    ],
    55: [
        ('Pat Pattison – Introduction to prosody in songwriting', 'OsuAkEOODt4'),
        ('Pat Pattison – Rhyme types', 'PSoxtl0XyxA'),
        ('Pat Pattison – Master class: melodic rhythm and lyric rhythm', 'NXVyy4BU9ac'),
        ('Pat Pattison – Object writing', 'WFZH6Dutrtk'),
    ],
    56: [
        ('How to write a topline melody and lyrics', 'TaPE8O_uWZQ'),
        ('Vocal melody hack: topline on a beat before writing lyrics', 'GHNmUPgnIE4'),
        ('5 proven tricks to make your chorus hit', '8w0EATQLjdk'),
        ('The secret to writing a great chorus', '9F65Ln4V0Y4'),
    ],
    57: [
        ('How to record vocals in your home studio', 'K4qTutSWvEg'),
        ('How to record vocals in FL Studio (complete beginner guide)', 'FF3_-xSeL38'),
    ],
    58: [
        ('The easiest way to tune and edit vocals in FL Studio (Pitcher vs NewTone)', 'f9FBKiIyF3s'),
        ('How to tune vocals in FL Studio (clean, natural pitch correction)', '12ffCQPLeNE'),
    ],
    59: [
        ('This vocal chain works every time', 'v5xBQdnX6Ow'),
        ('Mixing pop vocals', 'tVkvV4MY6s0'),
        ('Mixing tutorial: de-essing', 'NhXbTfcWKmY'),
    ],
    60: [
        ('Music business explained: split sheets and co-writing', '5U-eeL5Ozys'),
        ('Five ways to find amazing vocals for your songs', 'HDpBM3HNZQc'),
        ('What is a split sheet (and how many do it wrong)', 'SiHiymC0f7c'),
    ],
    61: [
        ('Vocal chop melody tutorial: the basics', 'bz1P_YKjZL8'),
        ('How to quickly slice a vocal with Slicex', 'Y3dtvN1mFN0'),
        ('How to make vocal chops (future bounce)', 'KErUDQvXcyQ'),
    ],
    62: [
        ('5 essential bridge techniques for songwriters', 'ZSvAoE9xx94'),
    ],
    63: [
        ('How to master for streaming: LUFS and normalization explained', '4ub6YNQBrgo'),
        ('Mastering – how loud? Peak vs RMS vs LUFS', 'NsFOKCdbs88'),
        ("Why your mastered tracks don't match: loudness and true peak", 'tNAD_K3vTVY'),
    ],
    64: [
        ('FL Studio mastering with only stock plugins', 'xy5aG6cfhTo'),
        ('How to mix and master EDM like a pro', 'JPp3i_0xlCk'),
        ("Clippers vs limiters: what's the difference and why it matters", 'rn1O4KoEoyU'),
        ('Clippers vs limiters – Fuseroom Studio masterclass', 'kO3p9ii16zM'),
    ],
    65: [
        ('How to export stems in FL Studio (the right way)', 'mBdVRDLIiCk'),
        ('How to make a sped-up version of your song', 'Jt9sfBQlwpo'),
    ],
    66: [
        ("Build your artist brand in 3 steps (it's not about your logo)", 'xtzKjOgcj8o'),
        ('Music branding for artists: a complete guide', 'o_qBmdo2nX4'),
        ('How I make cover art as an independent artist', '0wQ-at6dloM'),
        ('What makes a great album cover?', 'H7uiM-FqRfM'),
    ],
    67: [
        ('Music royalties explained: how independent artists get paid', 'EbMtZ9apjOk'),
        ('Music publishing explained: PROs, mechanicals, sync and sampling', 'YeM_n2OyPLc'),
        ('Submit music for Spotify editorial playlists, step by step', 'wB1vDIp4m0Q'),
        ('How to access Spotify for Artists before your first release', 'DoX9uALwmLo'),
    ],
    68: [
        ('The secrets to song virality on TikTok (with Chaotic Good)', 'v1rP3cpilkM'),
        ('How to make a song go viral on TikTok', 'ux8hwKppH0I'),
        ('Pro producer reveals the cheat code to a viral TikTok song', 'dWwuIOFxu-w'),
    ],
    69: [
        ('How to make a music visualizer – free and easy', 'IwTjLYdiC9U'),
        ('The ultimate SubmitHub guide', 'cy-Ri5yCLAU'),
        ('How to use SubmitHub to reach bloggers and Spotify curators', 'riKrCyz89RE'),
    ],
    70: [
        ('How to send demos to record labels (even with no followers)', 'xbXWHgo_EHY'),
        ('Get signed to a record label – how it actually works', 'MzDtUykxQFo'),
        ('5 tips on how to properly submit demos to labels', 'd0NGbVh8Cd4'),
    ],
    71: [
        ('The 5 most useful Spotify for Artists metrics', '5OyRlozAm3A'),
        ('Is this the best Spotify release strategy?', 'GV4yJQDsyyU'),
        ('How Laufey used Spotify for Artists to maximize her release', 'tmI7R9FRgRg'),
    ],
    72: [
        ('How to make an electronic pop song (The Chainsmokers, Cheat Codes, Zedd, Grey)', '-xe7Ge_JYIA'),
        ('The Chainsmokers – Closer: full FL Studio remake', 'axwfb7_4hdo'),
        ('The Chainsmokers with Guy Raz: making Closer, Roses and Selfie', '_Ji35wEK89k'),
    ],
    73: [
        ('How to write a Chainsmokers song (with Aaron Hurt)', 'E1GZspb3LAw'),
        ('The Chainsmokers on making Roses', 'HlUGRbPLn-4'),
    ],
    74: [
        ('Future bass drop tutorial: easy, pro-sounding vocal chops', 'JJnYvPct1jA'),
        ('How to make pop music vocal chops', 'XAUgeiYCZJk'),
        ('How to produce a pop song (Marshmello and Chainsmokers style)', '37w2Y4DCSlI'),
    ],
    75: [
        ('How to mix vocals for pop and EDM', 'hf15QZ_2hWM'),
        ('EDM pop vocals like The Chainsmokers and Calvin Harris', 'sO8i4RNMrSo'),
        ('How to mix EDM vocals like a pro', 'cPeFvZ6k7Uw'),
    ],
    76: [
        ('Alan Walker – Faded: full FL Studio remake + tutorial (Ayrlego)', 'FZAlfHKY1yc'),
        ('How to make Faded with 3x Osc (stock plugins)', 'zOhkfAm0nV8'),
        ('How to make EDM like Alan Walker – FL Studio tutorial', 'HRXXBEjGC0M'),
    ],
    77: [
        ('How to make an Alan Walker style melody', 'bDkzmEYx4mw'),
        ('Creating an epic Alan Walker-inspired melody', 'gunFpaQJTik'),
        ('Alan Walker in his bedroom studio: interview with FL Studio settings', 'WVyjuJJ9JEA'),
        ('Alan Walker on the story behind Faded', 'n7tC9Z19a0U'),
    ],
    78: [
        ('How to make an emotional EDM drop in FL Studio (every step explained)', '3kBjmDxYDKw'),
        ('How to make melodic EDM – FL Studio tutorial (free FLP)', 'rhMUcSOW6xI'),
        ('Spitfire LABS: basic composing with the free instruments', 'DBarl5QXfXw'),
        ('How to make epic war drums from normal toms', 'B8HrPsL7M0M'),
    ],
    79: [
        ('Mixing and mastering start to finish: melodic house', '4FZK7dWRpdQ'),
        ('Recording and mixing melodic EDM vocals', '5cjh-1UiGyk'),
    ],
    80: [
        ('From scratch: how to synthwave in FL Studio (free project)', 'IjyWHplKFXc'),
        ('How to make synthwave in FL Studio with stock plugins', '5sAiOXMzWbU'),
        ('How to make synthwave with The Midnight – playthrough and introduction', '19eNnzpwKuA'),
    ],
    81: [
        ('Synthwave Sessions 03: writing melodies', 'WlaSQaa9x8Y'),
        ('Synthwave chords demystified', 'w40wCWzOeY8'),
        ('How to create synthwave chord progressions', 'qsP7-oz-n-w'),
        ('Synthwave vocals like The Midnight', 'K19L9GHf_aM'),
    ],
    82: [
        ('Create your own tape saturation in your DAW', 'zovQptB9D58'),
        ('This is how I make synthwave leads', 'LMA4EkWzNxE'),
        ('80s synthwave tutorial part 1: beats, bass, lead and pads', 'mIbg4sJzCsg'),
        ('How to make 80s synthwave pop – FL Studio', 'nkY1IfxP_GM'),
    ],
    83: [
        ('Synthwave mastering in 5 easy steps (beginner friendly)', 'JoCxWa_gm10'),
        ('How to master synthwave', 'E3_vF_C-lsM'),
    ],
    84: [
        ('Memory Reboot FL Studio remake (free FLP and presets)', 'aLmY_53vS60'),
        ('Synthwave phonk like Memory Reboot by VØJ and Narvent', 'f4sDkI8b2wE'),
        ('How to make dark synthwave – FL Studio tutorial', 'kvaSX_9ERvk'),
        ('How to make phonk', 'ofw-2eFIfWc'),
    ],
    85: [
        ('How to make a dark synth melody in FL Studio', 'JPlQlBSpUmQ'),
        ('How to make dark melodies like Rezz', 'sTIrW46xh4I'),
        ('Making night drive synthwave from scratch', '768d3JKBXZQ'),
    ],
    86: [
        ('How to make drift phonk in FL Studio (full tutorial)', 'KfWZClVaoOs'),
        ('How to make the 808 cowbell (with a melody section)', 'HRWIxOEe1O4'),
        ('How to design a deep, dark ambience pad in Serum 2', 'Sr4ebVdfgAM'),
        ('How to use time stretch to make dark ambient pads', 'w2OCD9egEmA'),
    ],
    87: [
        ('How to make a sped-up version of your song', 'Jt9sfBQlwpo'),
        ('How to make slowed and sped-up versions in FL Studio', 'SF9eFMUb3VE'),
    ],
    88: [
        ('How to find your unique sound as a producer (no BS guide)', 'ZQ06MgrYxYI'),
        ('How to actually find your own unique sound (like Fred Again, Avicii)', 'w1LbjBG6w0w'),
        ('Build your signature sound: the Favorites method', 'aeIEhVnBtr8'),
    ],
    89: [
        ('How to combine genres effectively', 'UNHa5wasyuk'),
        ('How to make halftime drops (Serum 2 tutorial)', 'TeC_r78JSnk'),
        ('How to halftime with no plugins', '5AJU2lXQ2as'),
    ],
    90: [
        ('Writing the hook (an intuitive approach)', 'c94ozhd_FFo'),
        ('The entire hit songwriting formula in 320 seconds', 'ZDcpwoBC7sw'),
        ('How to write a hook: vocal melody theory hacks for your chorus', 'AiNwRs3N9sY'),
    ],
    91: [
        ('Start to finish: progressive house', 'O9WdcqJ6w5I'),
        ('Music production full process: making an EDM track', 'yaWax9cb7bE'),
    ],
    92: [
        ('How to mix vocals like the pros (step-by-step)', 'fEHJHXmTAYY'),
        ('How to get pro-level pop vocals in 13 minutes', 'R9WpENvy9TM'),
    ],
    93: [
        ('How to release a single in 2026 (step-by-step for independent artists)', 'XmKF68YO-s4'),
        ('How to promote a single in 2026: the 60-day plan', 'PYIuYYFHK9Q'),
        ("If I had to start releasing music from scratch, I'd do this", 'Cz3d-FPrZ2M'),
    ],
    94: [
        ('How to get honest feedback for your music (5 ways)', 'w0pEtzY4cJ0'),
        ('The formula I use to get useful feedback on my songs', 'VFdtg1Dk1k0'),
        ('Dealing with criticism as a musician', 'bvVSS93WpQE'),
    ],
    95: [
        ('How to make modern 80s synth pop (step-by-step, with vocals)', 'c3RFSpmvkuE'),
        ('How do you even start a song? Writing synthwave live', 'UMpXv3m9ALE'),
        ('How to make a synthwave song from scratch', 'rnILO37fnNs'),
    ],
    96: [
        ("Retro, but it's future bass (synthwave into a future bass drop)", 'DsUNFvEsoBc'),
        ('How to make synthwave bass in Serum (80s / The Weeknd / Kavinsky)', 'bAsQUxLxJ7M'),
        ('How to make an emotional future bass drop', 'wQjULrTmDgk'),
    ],
    97: [
        ('How to mix and master in FL Studio', 'cNC_Ukm7jpI'),
        ('How to mix and master EDM like a pro', 'JPp3i_0xlCk'),
    ],
    98: [
        ('The ultimate guide to Spotify for Artists', '4Q3s4ZyIKpM'),
        ("Spotify's new analytics explained: finding your loyal fans", 'pkqUCwPVhyw'),
    ],
    99: [
        ('In-depth song analysis: Blinding Lights – what makes it a hit?', 'lp1mKomq65w'),
        ('What makes this mix great? Blinding Lights', '3q9FdET2K8E'),
        ('Why Blinding Lights hits so hard', '-DkKsLPYUMA'),
    ],
    100: [
        ('How to write a chorus everyone will remember', 'tZUhF90PzQg'),
        ('Write a hit chorus in 5 minutes or less', 'jd2ZbC5uSKo'),
        ('How to write a chorus people remember – Songwriting 101', 'Nq9jimd0JbQ'),
    ],
    101: [
        ('No more boring productions: how to make your tracks stand out', '_p6eHANGl60'),
        ('How to make your music stand out', 'LKIP05CBRAo'),
        ('7 tips for unique sound design', 'wFivJ3q8Enc'),
    ],
    102: [
        ('Pop vocal processing: vocal chain, doubles and effects', 'Se_KE-j9qRk'),
        ('How the pros make vocal stacks and harmonies', 'f9QQiMQYEfA'),
        ('Vocal production part 4: ad-libs and harmonies (iZotope)', 'Ag73kfr9QHI'),
        ('Perfect vocal stacks, harmonies and dubs: editing and mixing', 'AC6Ks3UF3ho'),
    ],
    103: [
        ('How to promote your music on TikTok, Reels and Shorts', 'lWJ8Gn4iwX4'),
        ('How to make a song go viral: a practical step-by-step plan', 'VtQmL2xe9LQ'),
        ('Top 5 tips for music promotion on TikTok', 'Lu2hiUoywQA'),
    ],
    104: [
        ('Singles, EPs or albums? The best release strategy', '1Fp9s6NrnG0'),
        ('The ultimate 10-step plan to release your music', 'zcgxksEizMw'),
        ('How to release your own music and actually get streams', 'mRNlIiZX4Hs'),
    ],
}
