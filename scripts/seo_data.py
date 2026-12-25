"""Search and sharing data for every page, read by scripts/seo.py.

Keep each answer true to what the app page already says: these answers are shown on the
page and sent to search engines as structured data.
- title: about 50-62 characters, with the words people search for
- description: about 140-160 characters
- category: a schema.org applicationCategory that Google recognises
"""

SITE = 'https://ultimateplaystudio.com/'
BRAND = 'Ultimate Play Studio'
EMAIL = 'androidpyus@gmail.com'

HOME = {
    'title': 'Ultimate Play Studio – Private Apps & Games That Work Offline',
    'description': ('Ultimate Play Studio makes private apps and games: music, mental math, brain training, '
                    'puzzles, board and party games, voice notes, receipts and table scanning.'),
}

APPS = {
    'surjam': {
        'title': 'SurJam – Tabla, Sitar, Piano & Guitar App with Lessons',
        'description': ('Play 15 Indian and Western instruments on your phone: tabla, sitar, harmonium, bansuri, '
                        'piano, guitar and drums, with lessons, a tuner and a recorder.'),
        'category': 'MultimediaApplication', 'genre': 'Music',
        'share': 'Indian & Western instruments, lessons and a tuner',
        'faq': [
            ('Is SurJam free?',
             'Yes. SurJam is free to download and use. It shows ads from Google AdMob, and where the law requires it you are asked for consent first.'),
            ('Which instruments can I play in SurJam?',
             'Tabla, dholak and dhol, harmonium, sitar, bansuri, santoor, shehnai and veena, plus piano, guitar, ukulele, violin, xylophone, a 16-pad drum machine and a DJ loop launcher.'),
            ('Can I learn music with SurJam?',
             'Yes. There are step-by-step lessons for piano, guitar and tabla, ear training, a raga guide, a daily goal with practice streaks, and English or Sargam (Sa Re Ga) note labels.'),
            ('Does SurJam work offline, and do I need an account?',
             'SurJam works offline and needs no account or sign-up. Your recordings and progress stay on your phone, and the tuner analyses sound on your device without recording it.'),
        ],
    },
    'hokayantra': {
        'title': 'Hokayantra – Compass, Spirit Level, Ruler & Expense Tracker',
        'description': ('Offline toolkit: compass with True North, bubble level, ruler, metal detector, '
                        'flashlight, expense tracker, focus timer and HIIT workouts. 20 languages.'),
        'category': 'UtilitiesApplication', 'genre': 'Tools',
        'share': 'Compass, level, ruler, expenses, focus and workouts',
        'faq': [
            ('Is Hokayantra free?',
             'Yes. Hokayantra is free and shows ads from Google AdMob. Where the law requires it, you are asked for consent first.'),
            ('Does Hokayantra work offline?',
             'Yes. Every tool works without an internet connection, from the compass and spirit level to the expense tracker, focus timer and workout log.'),
            ('What tools are in Hokayantra?',
             'A compass with Magnetic and True North, GPS coordinates, bubble level, protractor, on-screen ruler, metal detector, magnifier, flashlight, unit converter, stopwatch, sound meter, the MoneyFlow expense tracker, the FocusFlow focus timer and workout timers.'),
            ('Which languages does Hokayantra support?',
             'English, Hindi, Bengali, Gujarati, Kannada, Malayalam, Marathi, Odia, Punjabi, Tamil, Telugu, Spanish, Portuguese, Indonesian, French, German, Japanese, Nepali, Assamese and Urdu.'),
        ],
    },
    'mathsurge': {
        'title': 'MathSurge – Mental Math Trainer, Vedic Maths & Brain Games',
        'description': ('Get faster at mental math with timed sprints, Vedic math tricks, Flash Anzan, MathDoku '
                        'and 2-player duels. 15 topics, practice for SAT, GRE, CAT and SSC.'),
        'category': 'EducationalApplication', 'genre': 'Education',
        'share': 'Mental math sprints, Vedic tricks and brain games',
        'faq': [
            ('Is MathSurge free?',
             'Yes. MathSurge is free and shows ads from Google AdMob. Where the law requires it, you are asked for consent first.'),
            ('Does MathSurge work offline?',
             'Yes. Every game works without an internet connection, and there is no sign-in or account. Your progress, streaks and history are stored only on your device.'),
            ('Can MathSurge help with exam preparation?',
             'Yes. You can practise for school maths and competitive exams such as SAT, GRE, GMAT, CAT, bank and SSC exams, with timed sprints across 15 topics and a Mistake Vault for spaced review.'),
            ('Does MathSurge teach Vedic math?',
             'Yes. The Tricks Academy covers mental math tricks and Vedic math sutras, and brain arenas such as Flash Anzan and Soroban build calculation speed.'),
        ],
    },
    'scribevault': {
        'title': 'ScribeVault – Private Voice to Text, Offline AI Transcription',
        'description': ('Record meetings, lectures and voice notes and transcribe them on your phone in 18 languages. '
                        'Speaker labels, summaries, action items. Encrypted, no ads.'),
        'category': 'BusinessApplication', 'genre': 'Productivity',
        'share': 'On-device transcription, speakers and summaries',
        'faq': [
            ('Are my recordings uploaded?',
             'No. Audio is transcribed on your device and never sent to a server. The internet is used only to download speech models and for Google Play billing.'),
            ('Does ScribeVault work offline?',
             'Yes. Speech-to-text runs on your phone, offline after a one-time model download.'),
            ('Which languages does ScribeVault transcribe?',
             'ScribeVault transcribes 18 languages, each in its own script, including Hindi in Devanagari, and it can translate speech into English.'),
            ('Is ScribeVault free?',
             'ScribeVault is free to download and includes 3 transcriptions a week, up to 2 minutes each. ScribeVault Pro, a monthly or yearly subscription through Google Play, removes the weekly limit and the 2-minute cap and adds PDF export.'),
        ],
    },
    'undercover': {
        'title': 'Undercover: Word Impostor – Party Game for 3 to 12 Players',
        'description': ('Pass-and-play word party game on one phone. Find the impostor with Civilian, Undercover and '
                        'Mr. White roles, 85 word pairs and custom words. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Party game',
        'share': 'Find the impostor: a party game on one phone',
        'faq': [
            ('How do you play Undercover?',
             'Pass the phone so each player privately sees their word. Civilians share a word, the Undercover gets a similar one, and Mr. White gets no word and has to bluff. Give one-word clues, discuss and vote someone out.'),
            ('How many players does Undercover need?',
             'Undercover is for 3 to 12 players on a single device.'),
            ('Is Undercover free?',
             'Yes. Undercover is free to play with ads from Google AdMob. You can watch a short optional ad to unlock custom word packs, and there are no in-app purchases.'),
            ('Does Undercover work offline?',
             'Yes. Gameplay works offline and there is no sign-in or account. Player names, custom words and match stats stay on your phone.'),
        ],
    },
    'rasidly': {
        'title': 'Rasidly – Offline Receipt Scanner, GST Report & Bill Reminders',
        'description': ('Scan receipts on your phone with no internet and no account. GST input tax credit reports, '
                        'bill and warranty reminders, document expiry alerts and budgets.'),
        'category': 'FinanceApplication', 'genre': 'Finance',
        'share': 'Offline receipts, GST reports and reminders',
        'faq': [
            ('Are my receipts uploaded?',
             'No. Receipts are read and stored on your phone and never uploaded. The internet is used only for Google Play billing and for usage metrics that Google ML Kit sends about text recognition.'),
            ('Does Rasidly make GST reports?',
             'Yes. Rasidly records GST, VAT or sales tax on every receipt and makes a GST input tax credit report with CGST, SGST, IGST and cess, by tax year or quarter. Rasidly keeps records and does not give tax advice.'),
            ('Is Rasidly free?',
             'Rasidly is free to download and includes 10 scans a month, bills and reminders, insights, one budget, the GST report, one warranty and two documents. Rasidly Pro, a monthly or yearly subscription, adds unlimited scans, PDF and CSV exports and more.'),
            ('Does Rasidly have ads?',
             'No. There are no ads, no sign-in and no accounts.'),
        ],
    },
    'scanrow': {
        'title': 'Scanrow – Scan Tables & PDFs to Excel Spreadsheets (XLSX, CSV)',
        'description': ('Turn printed tables, price lists and PDF pages into editable spreadsheets with on-device '
                        'text recognition, then export to .xlsx or .csv. No account, no ads.'),
        'category': 'BusinessApplication', 'genre': 'Productivity',
        'share': 'Printed tables and PDFs to editable spreadsheets',
        'faq': [
            ('What file formats can Scanrow export?',
             'Scanrow exports a .xlsx spreadsheet or a .csv file, which you can send to a spreadsheet app, email or cloud drive.'),
            ('Can Scanrow read PDFs?',
             'Yes. Import a PDF or share one to Scanrow. It reads text directly from digital PDFs for exact results, and batch mode puts several pages in one workbook.'),
            ('Is Scanrow free?',
             'Scanrow is free to download. You can export or copy 3 scans every month and import PDFs of up to 20 pages at a time. Scanrow Pro, a monthly or yearly subscription, adds unlimited exports, larger PDFs and more recognition languages.'),
            ('Are my documents uploaded?',
             'No. Your documents are read and stored on your phone and leave it only when you export or share them. There are no ads and no accounts.'),
        ],
    },
    'kodijunction': {
        'title': 'Kodi Junction – Gujarati Cowrie Board Game like Chowka Bhara',
        'description': ('Play the classic Gujarati cowrie shell board game: race your gotis home against the computer, '
                        'pass and play on one phone, or play online with friends.'),
        'category': 'GameApplication', 'genre': 'Board game',
        'share': 'The classic cowrie board game from Gujarat',
        'faq': [
            ('How do you play Kodi Junction?',
             'Throw four cowrie shells and count the open ones to move 1 to 4, or 8 when all land closed. Capture rival gotis, stay safe on the X squares, and be first to bring all four gotis to the centre.'),
            ('Can I play Kodi Junction online with friends?',
             'Yes. Play online with 2, 3 or 4 players: invite friends with a link or match with anyone. You can also play the computer or pass and play on one phone.'),
            ('Does Kodi Junction work offline?',
             'Yes. Playing the computer and pass and play need no internet and no account.'),
            ('Is Kodi Junction free?',
             'Yes. Kodi Junction is free to play, with ads and optional in-app purchases. Ads never appear during a match, and the one-time Heritage Pro Pass removes banner and between-match ads.'),
        ],
    },
    'blokonia': {
        'title': 'Blokonia – Classic Falling Block Puzzle Game, Play Offline',
        'description': ('A classic falling block puzzle for phones: rotate and drop blocks, clear lines and chase '
                        'high scores in Classic, Daily Challenge, Sprint and Zen modes.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Classic falling blocks: Classic, Daily, Sprint and Zen',
        'faq': [
            ('What game modes does Blokonia have?',
             'Classic with endless levels that speed up, a Daily Challenge with the same pieces for everyone, Sprint to clear 40 lines as fast as you can, and Zen with no game over.'),
            ('Does Blokonia work offline?',
             'Yes. Blokonia works offline with no account to create, and your game saves automatically.'),
            ('Is Blokonia free?',
             'Yes. Blokonia is free to play, with ads and optional in-app purchases. Remove Ads, a one-time purchase, turns off banner and between-game ads.'),
            ('Is Blokonia accessible?',
             'Settings include colour-blind patterns and reduced motion, and sound, music and vibration can each be switched off.'),
        ],
    },
    'snakesladders': {
        'title': 'Snakes & Ladders: Editions – Classic Dice Board Game Offline',
        'description': ('The classic snakes and ladders dice game in five editions, including Moksha Patam. Play the '
                        'computer or pass and play with 2 to 4 players. Works offline.'),
        'category': 'GameApplication', 'genre': 'Board game',
        'share': 'The classic dice board game in five editions',
        'faq': [
            ('Which editions are included?',
             'Classic and High Contrast are free. Moksha Patam, Serpientes y Escaleras and Winding Path are one-time edition packs, and you can watch a short video to play a full demo game of any pack first.'),
            ('How many players can play?',
             'Play against one to three computer players, or pass and play with 2 to 4 players on one phone or tablet.'),
            ('Does Snakes & Ladders: Editions work offline?',
             'Yes. It works offline with no account to create.'),
            ('Is it accessible?',
             'Yes. It has full TalkBack support, so the board is described and every roll is read out, plus token shapes, arrows on snakes and ladders, reduced motion and large text.'),
        ],
    },
    'mergequest': {
        'title': 'Merge Quest: Discovery Puzzle – Relaxing Fantasy Merge Game',
        'description': ('Merge magical items, fill patron orders and restore a fading fantasy world. 64 items, weekly '
                        'events, no time limits on the main board and offline play.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'A relaxing merge puzzle in a magical world',
        'faq': [
            ('How do you play Merge Quest?',
             'Drag two matching items together to make a higher-tier one, fill orders from the patrons who visit your board, and restore the world chapter by chapter.'),
            ('Does Merge Quest work offline?',
             'Yes. Merge Quest plays offline with no account to create.'),
            ('Is Merge Quest free?',
             'Yes. Merge Quest is free to play, with ads and optional in-app purchases. Remove Ads, a one-time purchase, turns off the banner and the in-between ads.'),
            ('Is there a time limit?',
             'No. There are no time limits on the main board, and undo, hints and auto-merge help when you are stuck.'),
        ],
    },
    'brainboost': {
        'title': 'BrainBoost – Brain Training Games for Memory, Focus & Math',
        'description': ('20 quick brain games for memory, focus, mental math and logic, a Daily Workout, a 75-second '
                        'Brain Age test and progress charts. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Brain training',
        'share': '20 quick games for memory, focus, math and logic',
        'faq': [
            ('What games are in BrainBoost?',
             'Twenty games for memory, focus, math, logic and words, including Memory Matrix, Dual N-Back, Schulte Grid, Stroop Clash, Speed Math and Word Scramble, with a Daily Workout of three challenges picked for you.'),
            ('Does BrainBoost work offline?',
             'Yes. BrainBoost plays offline with no account to create. Signing in to Google Play Games is optional, for cloud save, leaderboards and achievements.'),
            ('Is the Brain Age test a medical test?',
             'No. BrainBoost is for fun and everyday mental practice. It is not a medical or diagnostic tool.'),
            ('Is BrainBoost free?',
             'Yes. BrainBoost is free to play, with ads that never appear during play. Remove Ads, a one-time purchase, turns off the banner and the in-between ads.'),
        ],
    },
    'dotandgrain': {
        'title': 'Dot & Grain – Relaxing Sliding Tile Puzzle Game, Offline',
        'description': ('A calm sliding-tile brain puzzle on a wooden tray: 120 levels in five worlds, daily '
                        'challenges, an endless mode up to 8×8 and a pattern creator. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'A relaxing sliding-tile puzzle: 120 levels, daily challenges',
        'faq': [
            ('How do you play Dot & Grain?',
             'Slide coloured dots into the single empty gap on a wooden tray until the board matches the target pattern. Later worlds add fixed walnut pegs, a fifth colour on 5×5 boards and move-limited Blitz levels.'),
            ('Does Dot & Grain work offline?',
             'Yes. Every level, the daily challenge and endless mode play offline, with no account to create. Signing in to Google Play Games is optional, for the leaderboard and achievements.'),
            ('Is every puzzle solvable?',
             'Yes. Each board is made by scrambling a solved pattern with legal moves, so every puzzle can be solved, usually in the par number of moves shown on the target card.'),
            ('Is Dot & Grain free?',
             'Yes. Dot & Grain is free to play, with a small banner and an occasional ad between levels, never in the middle of a puzzle. A one-time purchase removes ads and unlocks every board and colour theme.'),
        ],
    },
    'drift15': {
        'title': 'Drift 15 – 15 Puzzle Speed Timer Game, Offline',
        'description': ('The classic 15 puzzle built for speed: a millisecond timer, averages, ranks, a daily scramble '
                        'and friend challenges, on boards from 3×3 to 8×8. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'The classic 15 puzzle, built for speed',
        'faq': [
            ('How do you play Drift 15?',
             'Slide the numbered tiles into the empty space until they match the target pattern. Tap a tile to slide its whole row or column, or drag it and it follows your finger.'),
            ('Does Drift 15 work offline?',
             'Yes. Every mode, including the daily scramble, plays offline with no account to create.'),
            ('Is every puzzle solvable?',
             'Yes. Every scramble is checked before you see it, and rated from Easy to Expert against others of the same size.'),
            ('Is Drift 15 free?',
             'Yes. Drift 15 is free to play, with a small banner on menu screens and an occasional ad between puzzles, never while you play. You can also choose to watch an ad for Zen hints or a 24-hour theme trial. A one-time purchase removes ads and includes both.'),
        ],
    },
    'gridfit': {
        'title': 'GridFit – Logic Block Puzzle Game, Offline',
        'description': ('Rotate and fit every block into the grid: 100 logic puzzles, an endless arcade and a daily '
                        'challenge with the same pieces for everyone. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': '100 block puzzles, an endless arcade and a daily challenge',
        'faq': [
            ('How do you play GridFit?',
             'Drag blocks from the tray onto the grid. In Challenge levels, tap a block to rotate it and fit every piece around the walls. In Endless and Daily games, fill rows and columns to clear them.'),
            ('Does GridFit work offline?',
             'Yes. Every level, Endless Arcade and the Daily Challenge play offline with no account to create. Ads need an internet connection.'),
            ('Is every level solvable?',
             'Yes. All 100 Challenge levels are checked by a solver, and hints can place a block for you when you are stuck.'),
            ('Is GridFit free?',
             'Yes. GridFit is free to play, with a banner on menu screens, an occasional ad between levels, and optional reward videos for extra hints or a revive. There are no in-app purchases.'),
        ],
    },
    'sortopia': {
        'title': 'Sortopia – Colourful Sorting Puzzle Game, Offline',
        'description': 'A colourful sorting puzzle game: 100 levels in five worlds, a daily challenge, endless mode, an album to fill and rooms to restore. No timers. Plays offline.',
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': '100 colourful sorting puzzles in five worlds',
        'faq': [
            ('How do you play Sortopia?',
             'Tap an object and then the basket or shelf it belongs to, or drag it straight there. Baskets may ask for a colour, kind, shape or size, and later levels combine rules.'),
            ('Does Sortopia work offline?',
             'Yes. Every level, the daily challenge and endless mode play offline, with no account to create. Ads and purchases need an internet connection.'),
            ('Is every level solvable?',
             'Yes. All 100 levels are checked by a solver, and hints can point you to a good next move when you are stuck.'),
            ('Is Sortopia free?',
             'Yes. Sortopia is free to play and every level can be finished for free. Players aged 2–5 see no ads, and players aged 6–12 see only reward videos they choose to watch. From 13, there are also occasional ads between levels, never during a puzzle. Optional one-time purchases remove the ads between levels or add three board backgrounds. There are no coin packs or loot boxes.'),
        ],
    },
    'beadamid': {
        'title': 'Beadamid – 3D Bead Puzzle Game, Offline',
        'description': ('Fit twelve bead pieces onto a flat peg board or up a 3D pyramid: 120 puzzles in five tiers '
                        'and a daily challenge. Plays offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': '120 bead puzzles on a peg board and a 3D pyramid',
        'faq': [
            ('How do you play Beadamid?',
             'Drag the twelve bead pieces from the tray onto the board until every peg is filled. Tap a piece to rotate it and double-tap to flip it. In 3D puzzles, build up a five-layer pyramid that you can turn, tilt and zoom.'),
            ('Does Beadamid work offline?',
             'Yes. Every puzzle and the Daily Challenge play offline, with no account to create. Ads and the Zen Pack purchase need an internet connection.'),
            ('Is every puzzle solvable?',
             'Yes. Every puzzle is checked to have a solution, and a hint places one piece where it belongs when you are stuck.'),
            ('Is Beadamid free?',
             'Yes. Beadamid is free to play and every puzzle can be finished for free. There are no ads while you play: a banner on the level list, a short ad now and then after you finish a puzzle, and a video only if you ask for more than three hints on one puzzle. An optional one-time Zen Pack removes all ads, gives unlimited hints and adds a calm Zen theme.'),
        ],
    },
    'candyballsort': {
        'title': 'Candy Ball Sort – Color Sorting Puzzle Game',
        'description': ('Sort glossy candy balls into tubes, one color per tube: big 10×10 boards, a daily challenge, '
                        'arcade modes and 10 skins. Every board is solvable.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Sort candy balls by color on boards up to 10×10',
        'faq': [
            ('How do you play Candy Ball Sort?',
             'Tap a tube to lift its top ball, then tap another tube to drop it there. A ball can land on an empty tube or on a ball of the same color. Use the buffer slots above the board to park a ball for later. Fill every tube with a single color to clear the level.'),
            ('Is every board solvable?',
             'Yes. Every board is checked with a solver before you play it. If a move leaves a board that can no longer be solved, the game tells you straight away, so you can undo instead of playing on.'),
            ('Does Candy Ball Sort work offline?',
             'Yes. Every level, the Daily Challenge and the arcade modes play offline, with no account to create. Ads need an internet connection.'),
            ('Is Candy Ball Sort free?',
             'Yes. Candy Ball Sort is free to play and every level can be finished for free. There are no ads while you sort: a short ad now and then between levels from level 9, and a video only when you choose one, for an extra buffer slot or a missed Daily Challenge. There are no purchases.'),
        ],
    },
    'tapgrid': {
        'title': 'Tap Grid – Arrow Puzzle Game',
        'description': ('Tap arrows to slide them off the board in the right order: 35+ board shapes from fruits to world landmarks, stones, locks, ice '
                        'and bombs, a daily puzzle and a 60-second Rush mode. Every level is solvable.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Slide every arrow off the board in the right order',
        'faq': [
            ('How do you play Tap Grid?',
             'Tap an arrow to slide it off the board in the direction it points. It only leaves if nothing is in its way; if another arrow blocks it, you lose a heart. Work out the right order and clear every arrow to finish the level.'),
            ('Is every level solvable?',
             'Yes. Every board is built to have a solution and is checked with a solver before you play it. Hints show you a safe move when you are stuck, and you can undo a move.'),
            ('Does Tap Grid work offline?',
             'Yes. Every level, the daily puzzle and Rush mode play offline, with no account to create. Ads and purchases need an internet connection.'),
            ('Is Tap Grid free?',
             'Yes. Tap Grid is free to play and every level can be finished for free. It shows a banner, a short ad after every third level you clear, and a video only when you choose one, for an extra life or two free hints. An optional Remove Ads purchase turns off banner and between-level ads, and hint packs are optional.'),
        ],
    },
    'pocketguild': {
        'title': 'Pocket Guild – Offline Dungeon Action RPG',
        'description': ('Explore a deep dungeon in quick runs, collect the gold and ore your enemies drop, defeat floor bosses and craft '
                        'stronger gear back at your guild outpost. A bite-sized action RPG that plays offline.'),
        'category': 'GameApplication', 'genre': 'Role Playing',
        'share': 'Explore the dungeon, defeat its bosses, craft your gear',
        'faq': [
            ('How do you play Pocket Guild?',
             'Drag the stick to move your hero, tap to slash and dash out of danger. Each dungeon floor is a few waves of monsters and a boss, and takes a couple of minutes. You keep all the gold and ore you pick up, even if your hero falls, and spend it back in town to forge better gear.'),
            ('Does Pocket Guild work offline?',
             'Yes. The dungeon, the forge and your outpost all play offline, with no account to create. Reward videos and purchases need an internet connection.'),
            ('Is Pocket Guild free?',
             'Yes. Pocket Guild is free to play. It shows a video only when you choose one, for example to double the rewards from a floor or to revive your hero. Gem packs, a Starter Pack and a Premium Battle Pass are optional purchases. Gold and gems can be spent on some random items, and the game shows the chances before you buy.'),
            ('Is there online multiplayer?',
             'No. Guild members, mercenaries and the rivals in the Abyss rankings are all run by the game, so you can play any time without waiting for other players.'),
        ],
    },
    'cubevolley': {
        'title': 'Cube Volley – Voxel Blaster Puzzle Game',
        'description': ('Send cute blaster bots to shoot spinning voxel sculptures apart, colour by colour: 48 models, '
                        'linked bot chains, boosters and a daily challenge.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Blast spinning voxel sculptures apart, one colour at a time',
        'faq': [
            ('How do you play Cube Volley?',
             'Tap a blaster bot in the queue to send it to the firing deck. Each bot fires only at cubes of its own colour on the spinning voxel sculpture. Plan the order so the deck never jams, and clear every cube to finish the stage.'),
            ('What are linked chains and hidden colour cores?',
             'Linked chains are two to five bots joined together that deploy at the same time. Hidden colour cores are cubes of a colour buried inside a model: they only appear once you blast away the cubes covering them.'),
            ('Does Cube Volley work offline?',
             'Yes. You can play every level and the Daily Challenge offline, with no account to create. Ads and purchases need an internet connection.'),
            ('Is Cube Volley free?',
             'Yes. From level 3, a short ad may appear when you continue to the next level, at most once every 45 seconds, and reward videos play only when you choose one. There are no banner ads. Optional purchases include Remove Ads, coin packs and a permanent extra firing pad.'),
        ],
    },
    'citytourrunner': {
        'title': 'City Tour Runner – 3D Endless Runner Through India',
        'description': ('Run, jump and slide through Ahmedabad, Mumbai, Jaipur and Bengaluru, then do tricks down '
                        'Himalayan snow: endless levels, daily challenges, festivals.'),
        'category': 'GameApplication', 'genre': 'Action',
        'share': 'Run through India\'s cities and down Himalayan snow',
        'faq': [
            ('How do you play City Tour Runner?',
             'Swipe left or right to change lanes, swipe up to jump and swipe down to slide under barriers. Collect coins, dodge auto-rickshaws, barricades and low banners, and reach the finish gate to clear the level. On snow levels you ride a hover-sled: swipe in the air to flip and spin for combo points.'),
            ('Which cities can I run through?',
             'Ahmedabad, Mumbai, Jaipur and Bengaluru, plus Himalayan downhill snow levels. Levels never run out: each new level builds a fresh track, and an Endless mode lets you chase your best distance.'),
            ('What is there to do every day?',
             'A Daily Challenge track that is the same for everyone, three daily missions with a reward chest, a seven-day login streak, postcards to collect in each city, weekend events, and festival events for Christmas, Uttarayan, Holi and Diwali. Optional evening reminders are off unless you turn them on.'),
            ('Is City Tour Runner free, and does it work offline?',
             'Yes. It is free to play and needs no account. You can play offline; ads and purchases need a connection. A short ad may appear after every third run, at most once every two minutes, and reward videos play only when you choose one. There are no banner ads, and a one-time Remove Ads purchase turns off the full-screen ads.'),
        ],
    },
    'villatilematch': {
        'title': 'Villa Tile Match – Relaxing Triple Tile Puzzle Game',
        'description': ('Match three tiles to clear layered boards across 60 levels in seven destinations, '
                        'then decorate your Mediterranean villa. Daily gifts, Zen mode, offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Match three tiles and decorate your seaside villa',
        'faq': [
            ('How do you play Villa Tile Match?',
             'Tap a tile to move it to your tray. Collect three of the same tile and they clear. Free the tiles on top to reveal the ones beneath, and empty the board before the tray fills up. Quick matches build combos and fill the Fever bar.'),
            ('How many levels are there?',
             'Sixty hand-crafted levels on a map across seven destinations: Mediterranean Terrace, Kyoto Tea Garden, Parisian Café, Amalfi Sunset, Kyoto Moon Garden, Paris Grand Boulevard and the Riviera Grand Tour. Encore tours keep going after level 60, and Zen mode lets you play with no pressure.'),
            ('What is there to do every day?',
             'A daily login gift on a seven-day calendar, a free spin of the lucky wheel, a Daily Challenge with streak rewards, and a Star Chest that opens as you earn stars. Coins you win pay for villa decorations and tile skins.'),
            ('Is Villa Tile Match free, and does it work offline?',
             'Yes. It is free to play, needs no account and plays offline; ads and purchases need a connection. From level 6, a short ad may appear between levels, after every second level and at most once every 90 seconds. Reward videos play only when you choose one. There are no banner ads. Optional purchases include a one-time Remove Ads bundle, coin packs and a booster pack.'),
        ],
    },
    'fruitclash': {
        'title': 'Fruit Clash – Drop & Merge Fruit Puzzle Game',
        'description': ('Drop kawaii 3D fruits, merge two of a kind and grow the giant watermelon. '
                        'Classic, Blitz, Zen and a Daily Challenge, with boosters and themes. Offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Drop, merge and grow the giant watermelon',
        'faq': [
            ('How do you play Fruit Clash?',
             'Move the dropper and let go to drop a fruit into the container. When two of the same fruit touch, they merge into the next, bigger fruit. Keep merging to reach the watermelon and beyond, and keep the pile below the top line: if fruits stay above it, the game is over.'),
            ('What game modes are there?',
             'Classic, where you play until the container overflows; Blitz, a 90-second race for points; Zen, with no game over because the top of the container clears itself; and a Daily Challenge with a new setup and goal every day.'),
            ('What are boosters?',
             'Shake jostles every fruit in the container, Bomb clears the smaller fruits around the spot you tap, and Upgrade turns a fruit into the next one. You start with two of each, and when you run out you can watch a short video for a free one or get more in the Booster Starter Pack.'),
            ('Is Fruit Clash free, and does it work offline?',
             'Yes. It is free to play, needs no account and plays offline; ads and purchases need a connection. A short ad may appear when you leave the game-over screen, at most once every 90 seconds, and reward videos play only when you choose one. There are no banner ads. Optional purchases include a one-time Remove Ads bundle, coin packs and a booster pack.'),
        ],
    },
    'splashblaster': {
        'title': 'Splash Blaster – 3D Waterpark Puzzle-Shooter',
        'description': ('Aim your water blaster, bounce shots off the pool walls and match colours to set off '
                        'splash chains. Boosters, three pools and a Daily Pool Party. Offline.'),
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Aim, bounce and set off big splash chains',
        'faq': [
            ('How do you play Splash Blaster?',
             'Drag to aim the water blaster and let go to shoot. Hit a block that matches the colour of your shot and it pops along with every connected block of the same colour. Hit a different colour and that block takes the colour of your shot. Clear the board before you run out of shots or the blocks reach the danger line.'),
            ('What are boosters?',
             'Color Swap switches to your next colour, Mega Bomb blasts an area of blocks, and Rainbow Cannon pops blocks of any colour. You start with a few of each, and when you have none left you can watch a short video for a free one.'),
            ('What is in the VIP Pass?',
             'The VIP Pass is a one-time purchase, not a subscription. It turns off the full-screen ads between levels, unlocks the Golden Turbo blaster skin and gives you 1,000 coins.'),
            ('Is Splash Blaster free, and does it work offline?',
             'Yes. It is free to play, needs no account and plays offline; ads and purchases need a connection. A short ad may appear when you move on to the next level, at most once every 90 seconds, and reward videos play only when you choose one. There are no banner ads. Optional purchases are Remove Ads, the VIP Pass and two coin packs.'),
        ],
    },
    'coilclash': {
        'title': 'Coil Clash – 3D Snake Arena Battle',
        'description': 'Swipe to steer, eat to grow and devour smaller rivals in a 3D snake arena. Four modes, arena bosses, skins and daily quests. Offline.',
        'category': 'GameApplication', 'genre': 'Arcade',
        'share': 'Eat, grow and devour your rivals',
        'faq': [
            ('How do you play Coil Clash?',
             'Swipe anywhere to steer your snake and eat pickups to raise your Power. Run into rivals with less Power to devour them, stay away from stronger ones, and hold Boost to speed up. Boosting uses stamina, which refills over time.'),
            ('What are the four game modes?',
             'Classic is a two and a half minute match with a boss. Endless has no clock. Boss Rush brings the boss in fast and angry. Time Attack gives you 90 seconds to grow as much as you can, with no boss.'),
            ('Are the rivals real players?',
             'No. Every rival is controlled by the game, so you can play any time, even offline.'),
            ('Is Coil Clash free, and does it work offline?',
             'Yes. It is free to play, needs no account and plays offline; ads and purchases need a connection. A short ad may appear after a match, at most once every 90 seconds, and reward videos play only when you choose one. There are no banner ads. Optional purchases are Remove Ads, the VIP Boss skin and three coin packs.'),
        ],
    },
    'turbocourier': {
        'title': 'Turbo Courier 3D – Rooftop Delivery Racing',
        'description': 'Leap rooftops, fly through neon rings and deliver the package before time runs out. Three routes, three vans, nitro and drifting. No ads.',
        'category': 'GameApplication', 'genre': 'Racing',
        'share': 'Leap rooftops. Deliver on time.',
        'faq': [
            ('How do you play Turbo Courier 3D?',
             'The van drives itself, so you steer, boost and brake. Jump the gaps between rooftops, dodge the barriers and reach the green delivery pad before time runs out. Crashes damage the package, and a wrecked package ends the run.'),
            ('How do nitro and drift work?',
             'Hold Nitro for a burst of speed. It refills over time, and faster while you drift, so sliding through a turn sets up your next boost.'),
            ('Are the rivals real players?',
             'No. You race computer-controlled couriers and a ghost of your own best run, so you can play any time, even offline.'),
            ('Is Turbo Courier 3D free, and does it work offline?',
             'Yes. It is free to play, has no ads or in-app purchases, needs no account and works fully offline.'),
        ],
    },
    'tinysiege': {
        'title': 'Tiny Siege 3D – Catapult Castle Game',
        'description': 'Aim your catapult, topple fortresses and shatter the crystals inside. 100 levels in 12 lands, plus a fortress editor. No ads, plays offline.',
        'category': 'GameApplication', 'genre': 'Action',
        'share': 'Aim. Fire. Topple the fortress.',
        'faq': [
            ('How do you play Tiny Siege 3D?',
             'Drag down to aim your catapult and let go to fire. Break every crystal in the fortress before you run out of shots. The fewer shots you use, the more stars you earn.'),
            ('What kinds of ammunition are there?',
             'Boulders are free and always available. Fire bombs explode on impact, and split shots break into three rocks. TNT barrels inside a fortress explode when you hit them.'),
            ('How many levels are there?',
             '100 levels across 12 lands, plus a new Daily Siege every day and a fortress editor where you build and test your own.'),
            ('Is Tiny Siege 3D free, and does it work offline?',
             'Yes. It is free to play, has no ads or in-app purchases, needs no account and works fully offline.'),
        ],
    },
    'dominorush': {
        'title': 'Domino Rush 3D – Chain Reaction Puzzle',
        'description': 'Fill the gaps, launch the marble and watch the whole domino chain fall. 20 hand-made tables, a daily table and a sandbox. No ads, plays offline.',
        'category': 'GameApplication', 'genre': 'Puzzle',
        'share': 'Fill the gaps. Launch. Watch it all fall.',
        'faq': [
            ('How do you play Domino Rush 3D?',
             'Each table has gaps in its domino line. Drag your finger to lay the missing dominoes, fit the bridges and rails, then launch the marble. Knock down every star to win.'),
            ('How do I earn three stars?',
             'Win on your first launch. A second try earns two stars and later tries earn one. You can replay any level you have cleared to improve.'),
            ('Can I build my own domino runs?',
             'Yes. The sandbox opens after level 5. Draw your own lines, launch them, and your layout is kept for next time.'),
            ('Is Domino Rush 3D free, and does it work offline?',
             'Yes. It is free to play, has no ads or in-app purchases, needs no account and works fully offline.'),
        ],
    },
}
