<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>رحلة الإمارات - لعبة التحدي الجماعية</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;600;700;800;900&display=swap" rel="stylesheet">
    <style>
        * {
            font-family: 'Cairo', sans-serif;
            box-sizing: border-box;
        }
        body {
            background-color: #f5f5f4;
            color: #1c1917;
            overflow-x: hidden;
        }
        /* Smooth Car Movement & Rotation */
        .car-token {
            transition: transform 0.55s cubic-bezier(0.34, 1.56, 0.64, 1);
            pointer-events: none;
        }
        .car-rotate {
            transition: transform 0.35s ease-out;
        }
        .car-active-pulse {
            animation: activeCarPulse 1.5s infinite ease-in-out;
        }
        @keyframes activeCarPulse {
            0%, 100% { filter: drop-shadow(0 0 4px rgba(245, 158, 11, 0.9)); }
            50% { filter: drop-shadow(0 0 14px rgba(239, 68, 68, 1)); }
        }
        /* Highway Animated Dashes */
        .highway-dashes {
            animation: dashMove 18s linear infinite;
        }
        @keyframes dashMove {
            to { stroke-dashoffset: -240; }
        }
        /* Radar Flash Overlay */
        @keyframes radarFlashAnim {
            0% { opacity: 0.96; }
            25% { opacity: 0.25; }
            50% { opacity: 0.92; }
            100% { opacity: 0; }
        }
        .radar-flash-active {
            animation: radarFlashAnim 0.7s ease-out forwards;
        }
        /* Custom Scrollbar */
        ::-webkit-scrollbar { width: 6px; height: 6px; }
        ::-webkit-scrollbar-track { background: #e7e5e4; border-radius: 8px; }
        ::-webkit-scrollbar-thumb { background: #a8a29e; border-radius: 8px; }
        ::-webkit-scrollbar-thumb:hover { background: #78716c; }
    </style>
</head>
<body class="min-h-screen flex flex-col bg-stone-100 text-stone-900 select-none">

    <!-- Radar Camera White Flash Overlay -->
    <div id="radarFlashOverlay" class="fixed inset-0 bg-white pointer-events-none opacity-0 z-50"></div>

    <!-- Top Navigation Header -->
    <header class="bg-gradient-to-l from-stone-900 via-stone-800 to-stone-900 text-white shadow-lg border-b-4 border-amber-500 sticky top-0 z-30">
        <div class="max-w-7xl mx-auto px-4 py-2.5 flex flex-wrap items-center justify-between gap-2">
            <div class="flex items-center gap-3">
                <div class="w-10 h-10 rounded-xl bg-gradient-to-br from-emerald-600 via-white to-red-600 p-0.5 shadow-md flex items-center justify-center">
                    <div class="w-full h-full bg-stone-900 rounded-[10px] flex items-center justify-center text-xl">🇦🇪</div>
                </div>
                <div>
                    <h1 class="text-lg sm:text-xl font-black tracking-tight text-amber-400">رحلة الإمارات</h1>
                    <p class="text-[11px] text-stone-300 font-semibold">من رأس الخيمة لين بوظبي • تحدي الشوارع والمخارج</p>
                </div>
            </div>

            <div class="flex items-center gap-2">
                <button type="button" id="soundToggleBtn" onclick="toggleSound()" class="px-3 py-1.5 rounded-xl bg-stone-700 hover:bg-stone-600 text-xs sm:text-sm font-bold flex items-center gap-1.5 transition border border-stone-600">
                    <span id="soundIcon">🔊</span>
                    <span id="soundLabel" class="hidden sm:inline">الصوت شغال</span>
                </button>
                <button type="button" onclick="openRulesModal()" class="px-3 py-1.5 rounded-xl bg-amber-500/20 hover:bg-amber-500/30 text-amber-300 border border-amber-500/40 text-xs sm:text-sm font-bold transition">
                    📜 قوانين اللعبة
                </button>
                <button type="button" id="restartBtnHeader" onclick="confirmResetGame()" class="hidden px-3 py-1.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white text-xs sm:text-sm font-bold transition shadow">
                    🔄 لعبة يديدة
                </button>
            </div>
        </div>
    </header>

    <!-- =======================================================================
         SCREEN 1: LOBBY & TEAM SETUP
         ======================================================================= -->
    <main id="setupScreen" class="flex-1 max-w-6xl w-full mx-auto px-4 py-6 flex flex-col justify-between">
        <div>
            <!-- Hero Banner -->
            <div class="bg-gradient-to-l from-amber-600 via-amber-500 to-yellow-500 rounded-3xl p-5 sm:p-7 text-stone-950 shadow-xl mb-6 relative overflow-hidden border-2 border-amber-300">
                <div class="relative z-10 max-w-3xl">
                    <span class="inline-block px-3 py-1 rounded-full bg-stone-900 text-amber-400 text-xs font-extrabold mb-2">🏁 تحدي اللمة والشباب في الإمارات</span>
                    <h2 class="text-2xl sm:text-4xl font-black mb-2 leading-tight">جهّز موترك وشد حيلك من رأس الخيمة لين بوظبي!</h2>
                    <p class="text-sm sm:text-base font-bold text-stone-900/90">
                        اختر بين <strong>شارع الشيخ زايد (E11)</strong> السريع والمليان رادارات وسالك، <strong>شارع محمد بن زايد (E311)</strong> الوسط، أو <strong>شارع الإمارات (E611)</strong> الهادي. الرحلة تمر بعواصم الإمارات السبع، وتقدر تغيّر المسار حتى دبي!
                    </p>
                </div>
                <div class="hidden md:flex absolute left-6 bottom-3 text-7xl opacity-25 pointer-events-none">🏜️🚙</div>
            </div>

            <!-- Team Count Selector -->
            <div class="bg-white rounded-2xl p-4 sm:p-5 shadow-md border border-stone-200 mb-6 flex flex-wrap items-center justify-between gap-4">
                <div>
                    <h3 class="text-base sm:text-lg font-black text-stone-800">كم فريق بيدخل التحدي اليوم؟</h3>
                    <p class="text-xs text-stone-500 font-semibold">يبدأ كل فريق برصيد 300 درهم في نقطة الانطلاق برأس الخيمة</p>
                </div>
                <div class="flex items-center gap-2" id="teamCountButtons">
                    <button type="button" onclick="setTeamCount(2)" data-count="2" class="team-count-btn px-4 py-2.5 rounded-xl font-black text-sm border-2 transition">2 فرق</button>
                    <button type="button" onclick="setTeamCount(3)" data-count="3" class="team-count-btn px-4 py-2.5 rounded-xl font-black text-sm border-2 transition">3 فرق</button>
                    <button type="button" onclick="setTeamCount(4)" data-count="4" class="team-count-btn px-4 py-2.5 rounded-xl font-black text-sm border-2 transition">4 فرق</button>
                </div>
            </div>

            <!-- Team Configuration Cards Grid -->
            <div id="teamsSetupGrid" class="grid grid-cols-1 md:grid-cols-2 gap-4 sm:gap-5 mb-6">
                <!-- Populated by JS -->
            </div>
        </div>

        <!-- Start Journey CTA -->
        <div class="bg-white rounded-2xl p-4 shadow-lg border border-stone-200 flex flex-col sm:flex-row items-center justify-between gap-4">
            <div class="flex items-center gap-3 text-xs sm:text-sm text-stone-600 font-bold">
                <span class="text-2xl">⛽</span>
                <span>كل موتر مفوّل بترول وعنده <strong>300 درهم</strong> بداية الرحلة. أول واحد يدش بوظبي هو الفايز!</span>
            </div>
            <button type="button" onclick="startGame()" class="w-full sm:w-auto px-8 py-4 rounded-2xl bg-gradient-to-l from-emerald-700 to-emerald-600 hover:from-emerald-600 hover:to-emerald-500 text-white font-black text-base sm:text-lg shadow-xl hover:shadow-emerald-600/30 transition transform active:scale-95 flex items-center justify-center gap-2 cursor-pointer">
                <span>🚀 ابدأ الرحلة من رأس الخيمة</span>
            </button>
        </div>
    </main>

    <!-- =======================================================================
         SCREEN 2: ACTIVE GAME BOARD (MAP + CONTROLS)
         ======================================================================= -->
    <section id="gameScreen" class="hidden flex-1 max-w-[1440px] w-full mx-auto px-3 sm:px-5 py-4">
        <!-- Live Event Ticker Banner -->
        <div id="eventTicker" class="bg-stone-900 text-amber-300 border border-amber-500/40 rounded-2xl px-4 py-2.5 mb-4 flex items-center justify-between gap-3 shadow-md">
            <div class="flex items-center gap-2.5 overflow-hidden">
                <span class="px-2 py-0.5 rounded-md bg-amber-500 text-stone-950 text-xs font-black shrink-0">أخبار الدرب</span>
                <p id="tickerText" class="text-xs sm:text-sm font-bold truncate">انطلقت الرحلة من رأس الخيمة! اختاروا شارعكم ومستوى السؤال.</p>
            </div>
            <span id="roundCounterBadge" class="text-xs font-extrabold text-stone-400 shrink-0">الجولة 1</span>
        </div>

        <div class="grid grid-cols-1 lg:grid-cols-12 gap-4 items-start">
            <!-- RIGHT/MAIN COLUMN (8 cols on lg): INTERACTIVE GEOGRAPHIC UAE MAP -->
            <div class="lg:col-span-8 bg-white rounded-3xl p-3 sm:p-4 shadow-xl border border-stone-200 flex flex-col">
                <div class="flex flex-wrap items-center justify-between gap-2 mb-2 px-1">
                    <div class="flex items-center gap-2">
                        <span class="text-lg">🗺️</span>
                        <h2 class="text-sm sm:text-base font-black text-stone-800">خريطة عواصم الإمارات السبع • طرق تقريبية</h2>
                    </div>
                    <!-- Map Legend -->
                    <div class="flex flex-wrap items-center gap-2 text-[10px] sm:text-xs font-bold">
                        <span class="flex items-center gap-1 bg-rose-50 text-rose-800 px-2 py-0.5 rounded-full border border-rose-300">🔴 الشيخ زايد (22)</span>
                        <span class="flex items-center gap-1 bg-amber-50 text-amber-800 px-2 py-0.5 rounded-full border border-amber-300">🟡 محمد بن زايد (27)</span>
                        <span class="flex items-center gap-1 bg-emerald-50 text-emerald-800 px-2 py-0.5 rounded-full border border-emerald-300">🟢 شارع الإمارات (32)</span>
                        <span class="flex items-center gap-1 bg-sky-50 text-sky-800 px-2 py-0.5 rounded-full border border-sky-300">⇄ نقطة تغيير المسار</span>
                    </div>
                </div>

                <!-- SVG Geographic UAE Map Container -->
                <div class="relative w-full rounded-2xl overflow-hidden border-2 border-stone-300 bg-[#bae6fd] shadow-inner">
                    <svg id="uaeMapSvg" viewBox="0 0 900 560" class="w-full h-auto block">
                        <defs>
                            <filter id="softShadow" x="-15%" y="-15%" width="130%" height="130%">
                                <feDropShadow dx="1" dy="2" stdDeviation="1.8" flood-color="#172033" flood-opacity="0.5"/>
                            </filter>
                            <pattern id="retroScanlines" width="4" height="4" patternUnits="userSpaceOnUse">
                                <path d="M0 3.5 H4" stroke="#102b43" stroke-width="0.45" opacity="0.20"/>
                            </pattern>
                        </defs>
                        <!-- Country outlines: Natural Earth 1:10m (public domain). -->
                        <rect width="900" height="560" fill="#bae6fd"/>
                        <g id="geographyLayer"></g>
                        <g id="gameMapOverlay">
                        <g id="interchangesLayer"></g>
                        <path id="highwayE611Border" fill="none" stroke="#14532d" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE611Path" fill="none" stroke="#16a34a" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE611Dash" fill="none" stroke="#dcfce7" stroke-width="1" stroke-dasharray="4,4"/>
                        <path id="highwayE311Border" fill="none" stroke="#78350f" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE311Path" fill="none" stroke="#d97706" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE311Dash" fill="none" stroke="#fef3c7" stroke-width="1" stroke-dasharray="4,4"/>
                        <path id="highwayE11Border" fill="none" stroke="#7f1d1d" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE11Path" fill="none" stroke="#dc2626" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>
                        <path id="highwayE11Dash" fill="none" stroke="#fee2e2" stroke-width="1" stroke-dasharray="4,4"/>
                        <g id="nodesLayer"></g>
                        <g id="emirateLabelsLayer"></g>
                        <g id="carsLayer"></g>
                        </g>
                    </svg>
                </div>

                <p class="text-[10px] text-stone-500 mt-1">الطرق تقريبية للعبة وليست للملاحة، ورموز الرادار وسالك تمثل أحداثاً تخيلية. بيانات الطرق © <a class="underline" href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener noreferrer">مساهمو OpenStreetMap</a>؛ الحدود من Natural Earth.</p>
                <!-- Map Bottom Icons Guide -->
                <div class="mt-2.5 flex flex-wrap items-center justify-between gap-2 text-[11px] font-bold text-stone-600 px-1">
                    <div class="flex flex-wrap items-center gap-3">
                        <span>🚦 البداية: رأس الخيمة</span>
                        <span>🏁 النهاية: بوظبي</span>
                        <span>🚧 سالك (-50 د.إ)</span>
                        <span>📸 رادار (-100 د.إ)</span>
                        <span>⚠️ مفاجأة درب</span>
                    </div>
                    <span class="text-sky-700 font-extrabold">⇄ تغيير المسار متاح حتى الوصول إلى دبي</span>
                </div>
            </div>

            <!-- LEFT COLUMN (4 cols on lg): ACTIVE TURN CONTROLS & SCOREBOARD -->
            <div class="lg:col-span-4 flex flex-col gap-4">
                <!-- Active Turn Card -->
                <div class="bg-white rounded-3xl p-4 sm:p-5 shadow-xl border-2 border-amber-400">
                    <div class="flex items-center justify-between gap-2 mb-3">
                        <span class="px-2.5 py-1 rounded-lg bg-amber-100 text-amber-900 text-xs font-black">🎯 الدور الحين على:</span>
                        <span id="activeTeamProgress" class="text-xs font-extrabold text-stone-500">محطة 0 / 26</span>
                    </div>

                    <!-- Team & Car Header -->
                    <div class="flex items-center gap-3 bg-stone-900 text-white p-3 rounded-2xl mb-3 shadow-inner">
                        <div id="activeTeamCarBadge" class="w-14 h-14 rounded-xl bg-stone-800 border border-stone-700 flex items-center justify-center p-1 shrink-0">
                            <!-- Top-down Car SVG -->
                        </div>
                        <div class="min-w-0 flex-1">
                            <h3 id="activeTeamName" class="text-base sm:text-lg font-black text-amber-400 truncate">فريق الذيد</h3>
                            <p id="activeTeamCarModel" class="text-xs text-stone-300 font-bold truncate">نيسان فتك VTC 4800</p>
                            <p id="activeTeamLocation" class="text-[11px] text-emerald-400 font-bold truncate mt-0.5">📍 رأس الخيمة (البداية)</p>
                        </div>
                        <div class="text-left shrink-0 bg-stone-800 px-3 py-2 rounded-xl border border-stone-700">
                            <span class="block text-[10px] text-stone-400 font-bold">الرصيد</span>
                            <span id="activeTeamMoney" class="text-sm sm:text-base font-black text-emerald-400">300 د.إ</span>
                        </div>
                    </div>

                    <!-- Highway Switcher (Exits) -->
                    <div id="highwaySelectorBox" class="mb-4 bg-stone-50 p-3 rounded-2xl border border-stone-200">
                        <div class="flex items-center justify-between mb-2">
                            <span class="text-xs font-black text-stone-800">1. شارعك الحالي (أو خذ مخرج وحوّل):</span>
                            <span id="selectedHighwayBadge" class="text-[10px] font-black px-2 py-0.5 rounded-md bg-amber-100 text-amber-800">محمد بن زايد</span>
                        </div>
                        <div class="grid grid-cols-3 gap-1.5">
                            <!-- E11 -->
                            <button type="button" onclick="selectHighway('e11')" id="btnLane_e11" class="p-2 rounded-xl border-2 border-stone-200 bg-white transition text-center flex flex-col items-center cursor-pointer">
                                <span class="text-[11px] sm:text-xs font-black text-rose-700">⚡ الشيخ زايد</span>
                                <span class="text-[10px] font-extrabold text-emerald-700 mt-0.5">22 محطة (سريع)</span>
                                <span class="text-[9px] font-bold text-rose-600">رادارات وسالك وايد</span>
                            </button>
                            <!-- E311 -->
                            <button type="button" onclick="selectHighway('e311')" id="btnLane_e311" class="p-2 rounded-xl border-2 border-amber-500 bg-amber-50 transition text-center flex flex-col items-center cursor-pointer">
                                <span class="text-[11px] sm:text-xs font-black text-amber-800">⚖️ محمد بن زايد</span>
                                <span class="text-[10px] font-extrabold text-stone-700 mt-0.5">27 محطة (وسط)</span>
                                <span class="text-[9px] font-bold text-amber-700">رادارات وعوائق وسط</span>
                            </button>
                            <!-- E611 -->
                            <button type="button" onclick="selectHighway('e611')" id="btnLane_e611" class="p-2 rounded-xl border-2 border-stone-200 bg-white transition text-center flex flex-col items-center cursor-pointer">
                                <span class="text-[11px] sm:text-xs font-black text-emerald-700">🛡️ شارع الإمارات</span>
                                <span class="text-[10px] font-extrabold text-stone-600 mt-0.5">32 محطة (آمن)</span>
                                <span class="text-[9px] font-bold text-emerald-600">بدون سالك ورادار أقل</span>
                            </button>
                        </div>
                        <p class="text-[10px] text-stone-500 font-bold mt-1.5 text-center">
                            🔄 تقدر تغيّر المسار خلال الطريق المشترك حتى دبي. بعد دبي تكمل على مسارك.
                        </p>
                    </div>

                    <!-- Question Difficulty Selector -->
                    <div id="difficultySelectionBox">
                        <p class="text-xs font-black text-stone-800 mb-2">2. اختر مستوى السؤال عشان تتحرك:</p>
                        <div class="flex flex-col gap-2">
                            <!-- Easy -->
                            <button type="button" id="btnDiffEasy" onclick="chooseDifficulty('easy')" class="w-full p-3 rounded-2xl border-2 border-emerald-200 bg-emerald-50/70 hover:bg-emerald-100 hover:border-emerald-500 transition flex items-center justify-between text-right disabled:opacity-45 cursor-pointer">
                                <div class="flex items-center gap-2.5">
                                    <span class="w-9 h-9 rounded-xl bg-emerald-600 text-white font-black flex items-center justify-center text-sm shadow">1</span>
                                    <div>
                                        <div class="font-black text-emerald-950 text-xs sm:text-sm">سؤال سهل (خطوة واحدة)</div>
                                        <div class="text-[11px] font-bold text-emerald-700">التكلفة: مجاني • الجائزة: +100 د.إ</div>
                                    </div>
                                </div>
                                <span class="px-2.5 py-1 rounded-lg bg-emerald-600 text-white text-xs font-black">مجاناً</span>
                            </button>

                            <!-- Medium -->
                            <button type="button" id="btnDiffMedium" onclick="chooseDifficulty('medium')" class="w-full p-3 rounded-2xl border-2 border-amber-200 bg-amber-50/70 hover:bg-amber-100 hover:border-amber-500 transition flex items-center justify-between text-right disabled:opacity-45 cursor-pointer">
                                <div class="flex items-center gap-2.5">
                                    <span class="w-9 h-9 rounded-xl bg-amber-500 text-stone-950 font-black flex items-center justify-center text-sm shadow">2</span>
                                    <div>
                                        <div class="font-black text-amber-950 text-xs sm:text-sm">سؤال متوسط (خطوتين)</div>
                                        <div class="text-[11px] font-bold text-amber-800">التكلفة: 100 د.إ • الجائزة: +200 د.إ</div>
                                    </div>
                                </div>
                                <span class="px-2.5 py-1 rounded-lg bg-amber-500 text-stone-950 text-xs font-black">100 د.إ</span>
                            </button>

                            <!-- Hard -->
                            <button type="button" id="btnDiffHard" onclick="chooseDifficulty('hard')" class="w-full p-3 rounded-2xl border-2 border-rose-200 bg-rose-50/70 hover:bg-rose-100 hover:border-rose-500 transition flex items-center justify-between text-right disabled:opacity-45 cursor-pointer">
                                <div class="flex items-center gap-2.5">
                                    <span class="w-9 h-9 rounded-xl bg-rose-600 text-white font-black flex items-center justify-center text-sm shadow">3</span>
                                    <div>
                                        <div class="font-black text-rose-950 text-xs sm:text-sm">سؤال صعب (3 خطوات)</div>
                                        <div class="text-[11px] font-bold text-rose-800">التكلفة: 200 د.إ • الجائزة: +350 د.إ</div>
                                    </div>
                                </div>
                                <span class="px-2.5 py-1 rounded-lg bg-rose-600 text-white text-xs font-black">200 د.إ</span>
                            </button>
                        </div>
                    </div>

                    <!-- Skip Turn Penalty Box (Shown if tire punctured or out of fuel) -->
                    <div id="penaltySkipBox" class="hidden bg-rose-50 border-2 border-rose-300 rounded-2xl p-4 text-center">
                        <div id="penaltySkipIcon" class="text-4xl mb-1">🛞</div>
                        <h4 id="penaltySkipTitle" class="font-black text-rose-900 text-base mb-1">الموتر مبنّجر!</h4>
                        <p id="penaltySkipDesc" class="text-xs font-bold text-rose-700 mb-3">الفريق يبدّل التاير هالدور وما يروم يتحرك.</p>
                        <button type="button" onclick="acknowledgeSkipTurn()" class="w-full py-2.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white font-black text-sm shadow transition cursor-pointer">
                            تخطي الدور والانتقال للفريق اللي بعده ⏭️
                        </button>
                    </div>
                </div>

                <!-- Teams Live Standings -->
                <div class="bg-white rounded-3xl p-4 shadow-lg border border-stone-200">
                    <h3 class="text-sm font-black text-stone-800 mb-3 flex items-center justify-between">
                        <span>🏆 ترتيب المتسابقين</span>
                        <span class="text-[11px] font-bold text-stone-400">حسب نسبة الوصول لبوظبي</span>
                    </h3>
                    <div id="scoreboardList" class="flex flex-col gap-2.5">
                        <!-- Populated by JS -->
                    </div>
                </div>
            </div>
        </div>
    </section>

    <!-- =======================================================================
         MODAL 1: TRIVIA QUESTION MODAL
         ======================================================================= -->
    <div id="questionModal" class="hidden fixed inset-0 bg-stone-950/75 backdrop-blur-sm z-40 flex items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-xl w-full p-5 sm:p-6 shadow-2xl border-2 border-amber-400">
            <div class="flex items-center justify-between gap-2 mb-3">
                <div class="flex items-center gap-2">
                    <span id="qModalDiffBadge" class="px-3 py-1 rounded-full bg-amber-100 text-amber-900 text-xs font-black">سؤال متوسط • خطوتين</span>
                    <span id="qModalRewardBadge" class="px-2.5 py-1 rounded-full bg-emerald-100 text-emerald-800 text-xs font-extrabold">+200 د.إ</span>
                </div>
                <div class="flex items-center gap-1.5 bg-stone-900 text-amber-400 px-3 py-1 rounded-full font-black text-sm">
                    <span>⏱️</span>
                    <span id="qTimerDisplay">20</span>
                </div>
            </div>

            <!-- Timer Progress Bar -->
            <div class="w-full bg-stone-200 h-2 rounded-full overflow-hidden mb-4">
                <div id="qTimerBar" class="bg-amber-500 h-full transition-all duration-1000" style="width: 100%"></div>
            </div>

            <div class="mb-4">
                <span id="qCategoryLabel" class="text-[11px] font-extrabold text-stone-400 block mb-1">تراث الإمارات</span>
                <h3 id="qQuestionText" class="text-lg sm:text-xl font-black text-stone-900 leading-snug">نص السؤال هنا؟</h3>
            </div>

            <div id="qOptionsGrid" class="grid grid-cols-1 gap-2.5 mb-4">
                <!-- Answer Options Buttons -->
            </div>

            <div id="qFeedbackBanner" class="hidden p-3 rounded-2xl text-center font-black text-sm"></div>
        </div>
    </div>

    <!-- =======================================================================
         MODAL 2: ROAD HAZARD / EVENT MODAL (PUNCTURE / OUT OF FUEL / RADAR)
         ======================================================================= -->
    <div id="roadEventModal" class="hidden fixed inset-0 bg-stone-950/75 backdrop-blur-sm z-40 flex items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-md w-full p-6 shadow-2xl border-2 border-rose-500 text-center">
            <div id="eventModalIcon" class="text-5xl mb-2">🛞</div>
            <h3 id="eventModalTitle" class="text-xl font-black text-stone-900 mb-1.5">بنّجر التاير!</h3>
            <p id="eventModalDesc" class="text-sm font-bold text-stone-600 mb-5 leading-relaxed">
                ضرب عليك التاير في نص الخط! تقدر تدفع 80 درهم حق راعي البنجر يصلحه الحين، أو تتريا وتفوّت دورك الياي.
            </p>
            <div id="eventModalActions" class="flex flex-col sm:flex-row gap-2.5">
                <!-- Populated dynamically -->
            </div>
        </div>
    </div>

    <!-- =======================================================================
         MODAL 3: VICTORY CELEBRATION MODAL
         ======================================================================= -->
    <div id="victoryModal" class="hidden fixed inset-0 bg-stone-950/85 backdrop-blur-md z-50 flex items-center justify-center p-4">
        <div class="bg-gradient-to-b from-amber-50 to-white rounded-3xl max-w-lg w-full p-6 sm:p-8 shadow-2xl border-4 border-amber-400 text-center">
            <div class="text-6xl mb-2">🏆🇦🇪</div>
            <span class="inline-block px-3 py-1 rounded-full bg-emerald-600 text-white text-xs font-black mb-2">وصلنا العاصمة بوظبي!</span>
            <h2 class="text-2xl sm:text-3xl font-black text-stone-900 mb-1">ناموس والف مبروك!</h2>
            <p id="winnerTeamHeadline" class="text-base sm:text-lg font-extrabold text-amber-700 mb-5">فريق العين على متن نيسان فتك</p>

            <div id="finalStandingsBox" class="flex flex-col gap-2 mb-6 text-right">
                <!-- Final Ranked Standings -->
            </div>

            <button type="button" onclick="resetToLobby()" class="w-full py-3.5 rounded-2xl bg-stone-900 hover:bg-stone-800 text-amber-400 font-black text-base shadow-lg transition cursor-pointer">
                🔄 العب جولة يديدة
            </button>
        </div>
    </div>

    <!-- =======================================================================
         MODAL 4: RULES & HOW TO PLAY MODAL
         ======================================================================= -->
    <div id="rulesModal" class="hidden fixed inset-0 bg-stone-950/75 backdrop-blur-sm z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-xl w-full p-5 sm:p-6 shadow-2xl border-2 border-stone-300 max-h-[90vh] overflow-y-auto">
            <div class="flex items-center justify-between mb-4">
                <h3 class="text-lg font-black text-stone-900">📜 قوانين لعبة رحلة الإمارات</h3>
                <button type="button" onclick="closeRulesModal()" class="w-8 h-8 rounded-full bg-stone-200 hover:bg-stone-300 font-black text-stone-700 cursor-pointer">✕</button>
            </div>
            <div class="space-y-3 text-xs sm:text-sm text-stone-700 font-semibold leading-relaxed">
                <div class="bg-amber-50 p-3.5 rounded-2xl border border-amber-200">
                    <h4 class="font-black text-amber-900 mb-1">🏁 الهدف من اللعبة:</h4>
                    <p>الانطلاق من <strong>رأس الخيمة</strong> والمرور بالفجيرة وأم القيوين وعجمان والشارقة ودبي وصولاً إلى <strong>بوظبي</strong>. كل فريق يبدأ برصيد <strong>300 درهم</strong>.</p>
                </div>
                <div class="bg-sky-50 p-3.5 rounded-2xl border border-sky-200">
                    <h4 class="font-black text-sky-900 mb-1">🛣️ الشوارع الثلاثة والمخارج في نص الدرب:</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>🔴 شارع الشيخ زايد (E11) - 22 محطة:</strong> يمر عبر E11 بعد دبي، مع رادارات وسالك وعوائق في اللعبة.</li>
                        <li><strong>🟡 شارع محمد بن زايد (E311) - 27 محطة:</strong> يمر عبر E311 بعد دبي ثم طرق متصلة إلى بوظبي.</li>
                        <li><strong>🟢 شارع الإمارات (E611) - 32 محطة:</strong> يمر عبر E611 بعد دبي ثم طرق متصلة إلى بوظبي.</li>
                        <li><strong>⇄ تغيير الشارع (المخارج):</strong> في بداية دورك تقدر تغيّر المسار على الطريق المشترك حتى محطة دبي. بعد دبي تواصل على المسار المختار.</li>
                    </ul>
                </div>
                <div class="bg-emerald-50 p-3.5 rounded-2xl border border-emerald-200">
                    <h4 class="font-black text-emerald-900 mb-1">💡 الأسئلة ومفاجآت الدرب:</h4>
                    <ul class="list-disc list-inside space-y-1">
                        <li><strong>سهل (مجاناً):</strong> خطوة واحدة + 100 د.إ | <strong>متوسط (100 د.إ):</strong> خطوتين + 200 د.إ | <strong>صعب (200 د.إ):</strong> 3 خطوات + 350 د.إ.</li>
                        <li><strong>📸 الرادار:</strong> لو زخّك الرادار يخصم <strong>100 درهم</strong>.</li>
                        <li><strong>🚧 سالك:</strong> المرور تحت بوابة سالك يخصم <strong>50 درهم</strong>.</li>
                        <li><strong>🛞 بنّجر أو ⛽ بترول:</strong> تدفع <strong>80 درهم</strong> وتكمل، أو تفوّت دورك الياي.</li>
                    </ul>
                </div>
            </div>
            <button type="button" onclick="closeRulesModal()" class="mt-5 w-full py-3 rounded-xl bg-stone-900 text-amber-400 font-black text-sm cursor-pointer">فهمت، يلا نكمل! 👍</button>
        </div>
    </div>

    <!-- Custom Confirm Modal (Instead of window.confirm) -->
    <div id="confirmResetModal" class="hidden fixed inset-0 bg-stone-950/75 backdrop-blur-sm z-50 flex items-center justify-center p-4">
        <div class="bg-white rounded-3xl max-w-sm w-full p-6 shadow-2xl border-2 border-stone-300 text-center">
            <div class="text-4xl mb-2">🔄</div>
            <h3 class="text-lg font-black text-stone-900 mb-1">تأكيد إعادة اللعبة</h3>
            <p class="text-xs font-bold text-stone-600 mb-5">متأكد تبغي ترد لشاشة البداية وتبدأ رحلة يديدة؟</p>
            <div class="flex gap-2.5">
                <button type="button" onclick="resetToLobby()" class="flex-1 py-2.5 rounded-xl bg-rose-600 hover:bg-rose-500 text-white font-black text-sm cursor-pointer">هي، ابدأ يديد</button>
                <button type="button" onclick="closeConfirmReset()" class="flex-1 py-2.5 rounded-xl bg-stone-200 hover:bg-stone-300 text-stone-800 font-black text-sm cursor-pointer">لا، كمل اللعب</button>
            </div>
        </div>
    </div>

    <script>
        /* ==========================================================================
           1. WEB AUDIO API SOUND EFFECTS (NO EXTERNAL AUDIO URLS)
           ========================================================================== */
        let audioCtx = null;
        let soundEnabled = true;

        function ensureAudio() {
            if (!soundEnabled) return null;
            if (!audioCtx) {
                const AudioContextClass = window.AudioContext || window.webkitAudioContext;
                if (AudioContextClass) audioCtx = new AudioContextClass();
            }
            if (audioCtx && audioCtx.state === 'suspended') {
                audioCtx.resume();
            }
            return audioCtx;
        }

        function playSound(type) {
            try {
                const ctx = ensureAudio();
                if (!ctx) return;
                const now = ctx.currentTime;

                if (type === 'start' || type === 'horn') {
                    // Car double horn beep
                    [440, 554].forEach((freq) => {
                        const osc = ctx.createOscillator();
                        const gain = ctx.createGain();
                        osc.type = 'sawtooth';
                        osc.frequency.setValueAtTime(freq, now);
                        gain.gain.setValueAtTime(0.08, now);
                        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.25);
                        osc.connect(gain);
                        gain.connect(ctx.destination);
                        osc.start(now);
                        osc.stop(now + 0.25);
                    });
                } else if (type === 'step') {
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = 'triangle';
                    osc.frequency.setValueAtTime(160, now);
                    osc.frequency.exponentialRampToValueAtTime(260, now + 0.14);
                    gain.gain.setValueAtTime(0.1, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.15);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(now);
                    osc.stop(now + 0.15);
                } else if (type === 'correct') {
                    [523.25, 659.25, 783.99].forEach((freq, i) => {
                        const osc = ctx.createOscillator();
                        const gain = ctx.createGain();
                        osc.type = 'sine';
                        osc.frequency.setValueAtTime(freq, now + i * 0.09);
                        gain.gain.setValueAtTime(0.12, now + i * 0.09);
                        gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.09 + 0.28);
                        osc.connect(gain);
                        gain.connect(ctx.destination);
                        osc.start(now + i * 0.09);
                        osc.stop(now + i * 0.09 + 0.28);
                    });
                } else if (type === 'wrong' || type === 'hazard') {
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = 'sawtooth';
                    osc.frequency.setValueAtTime(220, now);
                    osc.frequency.linearRampToValueAtTime(110, now + 0.35);
                    gain.gain.setValueAtTime(0.12, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.36);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(now);
                    osc.stop(now + 0.36);
                } else if (type === 'radar') {
                    // Camera shutter + high alert tone
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = 'square';
                    osc.frequency.setValueAtTime(1250, now);
                    osc.frequency.setValueAtTime(920, now + 0.1);
                    gain.gain.setValueAtTime(0.12, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.28);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(now);
                    osc.stop(now + 0.28);
                } else if (type === 'salik') {
                    const osc = ctx.createOscillator();
                    const gain = ctx.createGain();
                    osc.type = 'sine';
                    osc.frequency.setValueAtTime(980, now);
                    gain.gain.setValueAtTime(0.1, now);
                    gain.gain.exponentialRampToValueAtTime(0.001, now + 0.18);
                    osc.connect(gain);
                    gain.connect(ctx.destination);
                    osc.start(now);
                    osc.stop(now + 0.18);
                } else if (type === 'win') {
                    [523.25, 659.25, 783.99, 1046.5].forEach((freq, i) => {
                        const osc = ctx.createOscillator();
                        const gain = ctx.createGain();
                        osc.type = 'triangle';
                        osc.frequency.setValueAtTime(freq, now + i * 0.12);
                        gain.gain.setValueAtTime(0.15, now + i * 0.12);
                        gain.gain.exponentialRampToValueAtTime(0.001, now + i * 0.12 + 0.45);
                        osc.connect(gain);
                        gain.connect(ctx.destination);
                        osc.start(now + i * 0.12);
                        osc.stop(now + i * 0.12 + 0.45);
                    });
                }
            } catch (e) {
                // Ignore audio errors if blocked
            }
        }

        function toggleSound() {
            soundEnabled = !soundEnabled;
            document.getElementById('soundIcon').textContent = soundEnabled ? '🔊' : '🔇';
            document.getElementById('soundLabel').textContent = soundEnabled ? 'الصوت شغال' : 'الصوت مكتوم';
        }

        /* ==========================================================================
           2. REALISTIC TOP-DOWN VEHICLES (VTC, STATION, SAFARI, GMC) & COLORS
           ========================================================================== */
        const CAR_COLORS = [
            { id: 'white',  name: 'أبيض لؤلؤي', hex: '#f8fafc', stroke: '#475569' },
            { id: 'black',  name: 'أسود ملكي',  hex: '#1e293b', stroke: '#0f172a' },
            { id: 'gold',   name: 'ذهبي رملي',  hex: '#d97706', stroke: '#78350f' },
            { id: 'red',    name: 'أحمر عنابي', hex: '#dc2626', stroke: '#7f1d1d' },
            { id: 'blue',   name: 'أزرق نيلي',  hex: '#2563eb', stroke: '#1e3a8a' },
            { id: 'silver', name: 'فضي معدني',  hex: '#94a3b8', stroke: '#334155' }
        ];

        const VEHICLES = [
            {
                id: 'vtc',
                name: 'نيسان فتك VTC 4800',
                badge: 'ملك البر والخطوط',
                // Top-down detailed SVG facing RIGHT (+X)
                topDownSvg: (color, stroke = '#1e293b') => `
                    <svg viewBox="0 0 120 64" class="w-full h-full overflow-visible">
                        <!-- Shadow -->
                        <rect x="8" y="12" width="104" height="44" rx="12" fill="#0f172a" opacity="0.32"/>
                        <!-- Wheels -->
                        <rect x="20" y="6" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="78" y="6" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="20" y="51" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="78" y="51" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <!-- Spare Tire on Rear Door -->
                        <rect x="4" y="19" width="8" height="26" rx="3" fill="#1e293b" stroke="#64748b" stroke-width="1.2"/>
                        <!-- Main SUV Body -->
                        <rect x="11" y="10" width="99" height="44" rx="10" fill="${color}" stroke="${stroke}" stroke-width="2"/>
                        <!-- Iconic VTC Side Stripes -->
                        <path d="M16,13 L95,13" stroke="#dc2626" stroke-width="2.2"/>
                        <path d="M16,15.5 L92,15.5" stroke="#f59e0b" stroke-width="1.5"/>
                        <path d="M16,51 L95,51" stroke="#dc2626" stroke-width="2.2"/>
                        <path d="M16,48.5 L92,48.5" stroke="#f59e0b" stroke-width="1.5"/>
                        <!-- Snorkel on Right Front Fender -->
                        <path d="M72,9 L93,9 L95,12" fill="none" stroke="#0f172a" stroke-width="3" stroke-linecap="round"/>
                        <!-- Roof & Sunroof -->
                        <rect x="20" y="16" width="54" height="32" rx="5" fill="${color}" stroke="${stroke}" stroke-width="1.2"/>
                        <rect x="54" y="21" width="14" height="22" rx="2" fill="#0f172a" opacity="0.75"/>
                        <!-- Front Windshield -->
                        <path d="M74,15 L86,18 L86,46 L74,49 Z" fill="#0f172a" stroke="#334155" stroke-width="1"/>
                        <!-- Rear Glass -->
                        <path d="M14,17 L20,17 L20,47 L14,47 Z" fill="#0f172a"/>
                        <!-- Hood Lines -->
                        <line x1="88" y1="21" x2="106" y2="23" stroke="${stroke}" stroke-width="1" opacity="0.5"/>
                        <line x1="88" y1="43" x2="106" y2="41" stroke="${stroke}" stroke-width="1" opacity="0.5"/>
                        <!-- Headlights -->
                        <rect x="107" y="13" width="3.5" height="8" rx="1.5" fill="#fef08a"/>
                        <rect x="107" y="43" width="3.5" height="8" rx="1.5" fill="#fef08a"/>
                    </svg>
                `
            },
            {
                id: 'station',
                name: 'تويوتا ستيشن (لاندكروزر)',
                badge: 'هيبة وفخامة',
                topDownSvg: (color, stroke = '#1e293b') => `
                    <svg viewBox="0 0 120 64" class="w-full h-full overflow-visible">
                        <rect x="8" y="12" width="105" height="44" rx="13" fill="#0f172a" opacity="0.32"/>
                        <!-- Wheels -->
                        <rect x="21" y="6" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="79" y="6" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="21" y="51" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <rect x="79" y="51" width="22" height="7" rx="2.5" fill="#0f172a"/>
                        <!-- Wide Body -->
                        <rect x="10" y="9" width="102" height="46" rx="12" fill="${color}" stroke="${stroke}" stroke-width="2"/>
                        <!-- Chrome Roof Rails -->
                        <line x1="20" y1="15" x2="72" y2="15" stroke="#cbd5e1" stroke-width="2.2" stroke-linecap="round"/>
                        <line x1="20" y1="49" x2="72" y2="49" stroke="#cbd5e1" stroke-width="2.2" stroke-linecap="round"/>
                        <!-- Sunroof -->
                        <rect x="53" y="21" width="15" height="22" rx="2.5" fill="#0f172a" opacity="0.8"/>
                        <!-- Windshield -->
                        <path d="M74,14 L87,17 L87,47 L74,50 Z" fill="#0f172a" stroke="#475569" stroke-width="1"/>
                        <!-- Rear Window -->
                        <path d="M13,16 L19,16 L19,48 L13,48 Z" fill="#0f172a"/>
                        <!-- Sculpted Hood Bulges -->
                        <rect x="89" y="19" width="19" height="8" rx="3" fill="none" stroke="${stroke}" stroke-width="1" opacity="0.45"/>
                        <rect x="89" y="37" width="19" height="8" rx="3" fill="none" stroke="${stroke}" stroke-width="1" opacity="0.45"/>
                        <!-- LED Headlights -->
                        <rect x="108" y="12" width="4" height="9" rx="1.5" fill="#ffffff"/>
                        <rect x="108" y="43" width="4" height="9" rx="1.5" fill="#ffffff"/>
                    </svg>
                `
            },
            {
                id: 'safari',
                name: 'نيسان سفاري كبسولة',
                badge: 'راعي العراقيب',
                topDownSvg: (color, stroke = '#1e293b') => `
                    <svg viewBox="0 0 120 64" class="w-full h-full overflow-visible">
                        <rect x="10" y="12" width="100" height="44" rx="11" fill="#0f172a" opacity="0.32"/>
                        <!-- Off-road Wide Tires -->
                        <rect x="20" y="5" width="23" height="8" rx="3" fill="#0f172a"/>
                        <rect x="76" y="5" width="23" height="8" rx="3" fill="#0f172a"/>
                        <rect x="20" y="51" width="23" height="8" rx="3" fill="#0f172a"/>
                        <rect x="76" y="51" width="23" height="8" rx="3" fill="#0f172a"/>
                        <!-- Rear Spare Wheel -->
                        <rect x="5" y="19" width="8" height="26" rx="3" fill="#0f172a" stroke="#d97706" stroke-width="1.2"/>
                        <!-- Body -->
                        <rect x="12" y="10" width="96" height="44" rx="10" fill="${color}" stroke="${stroke}" stroke-width="2"/>
                        <!-- Safari Roof Rack -->
                        <rect x="22" y="16" width="46" height="32" rx="4" fill="none" stroke="#334155" stroke-width="1.8" stroke-dasharray="4,2"/>
                        <!-- Desert Safety Flag Whip -->
                        <line x1="16" y1="12" x2="4" y2="4" stroke="#64748b" stroke-width="1.5"/>
                        <polygon points="4,4 13,2 11,8" fill="#ef4444"/>
                        <!-- Windshield -->
                        <path d="M72,15 L84,18 L84,46 L72,49 Z" fill="#0f172a"/>
                        <!-- Steel Off-Road Front Bumper -->
                        <path d="M107,13 L112,17 L112,47 L107,51" fill="none" stroke="#1e293b" stroke-width="3.5" stroke-linecap="round"/>
                        <!-- Headlights -->
                        <circle cx="107" cy="17" r="3.2" fill="#fef08a"/>
                        <circle cx="107" cy="47" r="3.2" fill="#fef08a"/>
                    </svg>
                `
            },
            {
                id: 'gmc',
                name: 'جمس سييرا / يوكن (GMC)',
                badge: 'وحش الخطوط',
                topDownSvg: (color, stroke = '#1e293b') => `
                    <svg viewBox="0 0 120 64" class="w-full h-full overflow-visible">
                        <rect x="8" y="11" width="106" height="46" rx="10" fill="#0f172a" opacity="0.35"/>
                        <!-- Big American Wheels -->
                        <rect x="20" y="5" width="23" height="7.5" rx="2.5" fill="#0f172a"/>
                        <rect x="80" y="5" width="23" height="7.5" rx="2.5" fill="#0f172a"/>
                        <rect x="20" y="51.5" width="23" height="7.5" rx="2.5" fill="#0f172a"/>
                        <rect x="80" y="51.5" width="23" height="7.5" rx="2.5" fill="#0f172a"/>
                        <!-- Bold Muscular Body -->
                        <rect x="10" y="9" width="103" height="46" rx="9" fill="${color}" stroke="${stroke}" stroke-width="2.2"/>
                        <!-- Pickup Bed / Cabin Division -->
                        <rect x="14" y="14" width="28" height="36" rx="3" fill="#1e293b" stroke="#475569" stroke-width="1.2"/>
                        <!-- Cabin Roof -->
                        <rect x="44" y="14" width="32" height="36" rx="4" fill="${color}" stroke="${stroke}" stroke-width="1.3"/>
                        <!-- Windshield -->
                        <path d="M76,14 L88,16 L88,48 L76,50 Z" fill="#0f172a"/>
                        <!-- Massive Hood -->
                        <rect x="90" y="18" width="20" height="28" rx="3" fill="none" stroke="${stroke}" stroke-width="1.2" opacity="0.5"/>
                        <!-- GMC C-Shape LED Lights -->
                        <rect x="109" y="12" width="4" height="10" rx="1" fill="#fef08a"/>
                        <rect x="109" y="42" width="4" height="10" rx="1" fill="#fef08a"/>
                    </svg>
                `
            }
        ];

        /* Geographic coordinates (longitude, latitude). Roads were obtained from
           OSRM/OpenStreetMap (https://project-osrm.org/); country outlines are
           Natural Earth 1:10m (https://www.naturalearthdata.com/).
           All three routes share the capital-to-capital journey through Dubai.
           E311 and E611 use connecting roads at either end. */
        const ROAD_GEOMETRY = {"shared":[[[55.97606,25.78943],[55.97396,25.78552],[55.96978,25.78651],[55.96824,25.77143],[55.97364,25.75304],[55.97856,25.74068],[55.98227,25.73389],[55.98409,25.72523],[55.984,25.72282],[55.98255,25.71992],[55.978,25.71469],[55.97597,25.71392],[55.97048,25.71366],[55.9695,25.70543],[55.96691,25.69836],[55.96794,25.69197],[55.96656,25.68486],[55.96873,25.67729],[55.96969,25.66632],[55.95778,25.64961],[55.94395,25.62205],[55.95558,25.61593],[55.97337,25.61242],[55.97103,25.60562],[55.97057,25.60218],[55.97343,25.58776],[55.97498,25.55082],[55.97674,25.547],[55.98624,25.53812],[55.98812,25.5351],[55.99032,25.51616],[55.98976,25.5101],[55.97872,25.47406],[55.97937,25.45793],[55.98049,25.45541],[55.98427,25.45105],[55.98589,25.44735],[55.98585,25.44489],[55.98402,25.44064],[55.98441,25.43631],[55.98986,25.42362],[55.99146,25.41372],[55.99894,25.39458],[55.99982,25.38301],[56.0018,25.3797],[56.02209,25.35563],[56.02367,25.35213],[56.02352,25.3489],[56.02238,25.34649],[56.00672,25.3268],[56.00791,25.32193],[56.01219,25.31782],[56.01401,25.31306],[56.01391,25.299],[56.01311,25.298],[56.02385,25.30319],[56.02691,25.30361],[56.0417,25.30181],[56.04834,25.30179],[56.07566,25.29637],[56.08871,25.29849],[56.09558,25.2973],[56.10214,25.29816],[56.10465,25.29705],[56.1066,25.29378],[56.10853,25.29234],[56.11786,25.29161],[56.12081,25.29255],[56.12787,25.29971],[56.13194,25.30269],[56.13387,25.30327],[56.13884,25.30315],[56.14372,25.30525],[56.15312,25.30305],[56.15877,25.29954],[56.16606,25.29952],[56.16974,25.28469],[56.1688,25.27959],[56.16901,25.27641],[56.17658,25.25624],[56.17796,25.2546],[56.1822,25.25198],[56.18467,25.24646],[56.19416,25.2406],[56.19576,25.23282],[56.19859,25.22845],[56.20347,25.22409],[56.20605,25.2177],[56.21429,25.21327],[56.22029,25.20708],[56.22687,25.19577],[56.23235,25.18947],[56.23256,25.18745],[56.23137,25.18355],[56.23183,25.17945],[56.23294,25.17752],[56.24022,25.17259],[56.24549,25.17164],[56.24733,25.1705],[56.25259,25.1628],[56.25746,25.15888],[56.25929,25.15218],[56.26386,25.14612],[56.26743,25.14436],[56.2812,25.14301],[56.28423,25.14193],[56.28601,25.14023],[56.29039,25.13225],[56.29788,25.12572],[56.30236,25.13013],[56.31663,25.13],[56.3225,25.12823],[56.32395,25.12717],[56.32516,25.12813],[56.32659,25.12817],[56.32645,25.12879]],[[56.32645,25.12879],[56.33083,25.1253],[56.32777,25.12223],[56.28247,25.12318],[56.258,25.13308],[56.24263,25.13188],[56.23869,25.13269],[56.23179,25.13769],[56.22723,25.1427],[56.21763,25.15019],[56.2127,25.15258],[56.19947,25.15421],[56.19055,25.1574],[56.18021,25.15564],[56.1758,25.15604],[56.16677,25.15852],[56.16073,25.15869],[56.14749,25.16274],[56.13961,25.16365],[56.13568,25.163],[56.129,25.15918],[56.12357,25.15846],[56.11564,25.15995],[56.10879,25.15701],[56.10555,25.15634],[56.10193,25.15678],[56.09492,25.15992],[56.08174,25.16299],[56.06494,25.16266],[56.04554,25.15819],[56.02732,25.15849],[56.02331,25.15976],[56.01729,25.17627],[56.01313,25.18251],[56.00977,25.19038],[56.01091,25.20528],[56.00683,25.21398],[56.00629,25.21239],[56.00093,25.21016],[55.99133,25.20782],[55.98428,25.20741],[55.97845,25.2082],[55.95524,25.21379],[55.94729,25.21655],[55.92621,25.22951],[55.92215,25.23124],[55.9179,25.23189],[55.9143,25.24306],[55.8847,25.26684],[55.87714,25.27118],[55.87621,25.27292],[55.87627,25.27501],[55.87823,25.28168],[55.88173,25.28748],[55.88233,25.29259],[55.87529,25.30208],[55.86786,25.30925],[55.85311,25.33667],[55.85435,25.34649],[55.85239,25.36456],[55.85397,25.37087],[55.85373,25.37685],[55.85461,25.38188],[55.85296,25.38488],[55.8445,25.38688],[55.83676,25.39046],[55.83064,25.39206],[55.82254,25.39787],[55.81455,25.39982],[55.80691,25.40446],[55.79904,25.41076],[55.78824,25.42716],[55.78207,25.43192],[55.77605,25.43156],[55.77097,25.42922],[55.76658,25.42557],[55.76003,25.42383],[55.75312,25.42405],[55.74781,25.42627],[55.73007,25.42866],[55.72772,25.42774],[55.71717,25.42002],[55.71425,25.41918],[55.70411,25.42252],[55.68783,25.42513],[55.68171,25.42702],[55.67442,25.42555],[55.67228,25.42571],[55.66891,25.42685],[55.65162,25.43691],[55.64717,25.43786],[55.64263,25.4403],[55.62574,25.44509],[55.62154,25.44713],[55.6122,25.45381],[55.60413,25.46079],[55.58704,25.46958],[55.57858,25.47182],[55.55428,25.48641],[55.55283,25.48906],[55.55283,25.49499],[55.54144,25.52492],[55.53863,25.52959],[55.53798,25.53275],[55.54255,25.54468],[55.54796,25.5533],[55.55314,25.56526],[55.55519,25.56468]],[[55.55519,25.56468],[55.55415,25.56272],[55.55258,25.56352],[55.55388,25.56579],[55.55316,25.56605],[55.54835,25.55496],[55.54254,25.54493],[55.53784,25.53282],[55.538,25.53013],[55.5414,25.52465],[55.55243,25.49445],[55.54783,25.4935],[55.5376,25.48978],[55.53493,25.48817],[55.52072,25.47193],[55.50771,25.44437],[55.50201,25.42858],[55.49994,25.42632],[55.49099,25.42094],[55.48829,25.41802],[55.48223,25.40997],[55.47198,25.39187],[55.46244,25.38885],[55.44086,25.39192],[55.44036,25.39273],[55.44189,25.399],[55.43474,25.40464],[55.435,25.40519]],[[55.435,25.40519],[55.43548,25.40477],[55.43436,25.40473],[55.43747,25.40179],[55.43208,25.39833],[55.42774,25.39407],[55.42231,25.39019],[55.41501,25.38692],[55.41936,25.38024],[55.42286,25.37654],[55.40828,25.36302],[55.40426,25.35721],[55.40306,25.35672],[55.40304,25.35528],[55.39812,25.34844],[55.39828,25.34677],[55.39599,25.34381],[55.39478,25.34439],[55.39453,25.34548],[55.39528,25.34659]],[[55.39528,25.34659],[55.39661,25.34905],[55.39809,25.3482],[55.39828,25.34677],[55.39339,25.3395],[55.38991,25.33676],[55.39381,25.33084],[55.39463,25.32805],[55.37479,25.30674],[55.36533,25.30179],[55.36229,25.29902],[55.36096,25.29598],[55.35902,25.28586],[55.35742,25.28269],[55.33069,25.25821],[55.32616,25.25889],[55.31956,25.25028],[55.31423,25.24779],[55.30599,25.23926],[55.3045,25.23522],[55.30312,25.23349],[55.28901,25.22945],[55.28682,25.22823],[55.27118,25.20633],[55.26948,25.20584],[55.2653,25.20758],[55.27079,25.20478]]],"e11":[[[55.27079,25.20478],[55.27677,25.20151],[55.27693,25.20056],[55.27596,25.19967],[55.27646,25.19917],[55.27748,25.20122],[55.27431,25.20299],[55.27204,25.20583],[55.27082,25.20584],[55.2656,25.19789],[55.22965,25.15853],[55.21157,25.13043],[55.17711,25.10572],[55.14557,25.07905],[55.10441,25.03272],[55.10075,25.02686],[55.09829,25.02023],[55.09273,24.98676],[55.09076,24.97872],[55.08028,24.95984],[55.07561,24.95427],[55.07117,24.95093],[55.06607,24.94843],[54.96085,24.91203],[54.95242,24.90804],[54.94721,24.90432],[54.94231,24.8996],[54.92876,24.88171],[54.89795,24.85216],[54.87004,24.81235],[54.84794,24.76847],[54.82376,24.73624],[54.81969,24.7319],[54.78451,24.7015],[54.75391,24.66156],[54.71808,24.62305],[54.69773,24.57839],[54.69429,24.55082],[54.69304,24.54687],[54.68613,24.54009],[54.63142,24.46885],[54.62618,24.45783],[54.62238,24.45341],[54.61904,24.45112],[54.61501,24.44949],[54.52098,24.42287],[54.51712,24.42228],[54.49645,24.42272],[54.47553,24.42597],[54.4726,24.42749],[54.46074,24.43661],[54.45483,24.43986],[54.43748,24.4451],[54.42501,24.44357],[54.42134,24.44384],[54.40863,24.44879],[54.40703,24.45007],[54.40324,24.45576],[54.38731,24.44367],[54.3771,24.45401]]],"e311":[[[55.27079,25.20478],[55.28993,25.19454],[55.29201,25.19252],[55.29353,25.1897],[55.29398,25.1835],[55.29331,25.18208],[55.29178,25.18156],[55.2919,25.18268],[55.29677,25.18263],[55.31187,25.18047],[55.317,25.1785],[55.36208,25.12238],[55.36187,25.11919],[55.36116,25.11809],[55.34424,25.10972],[55.33038,25.09787],[55.32651,25.09859],[55.32156,25.09618],[55.31752,25.09841],[55.31526,25.09838],[55.31314,25.09712],[55.31007,25.09301],[55.30441,25.09512],[55.30003,25.10002]],[[55.30003,25.10002],[55.29817,25.10293],[55.30422,25.09527],[55.3103,25.09294],[55.30966,25.08883],[55.31748,25.0909],[55.31893,25.08773],[55.29296,25.06373],[55.28899,25.06148],[55.28394,25.06004],[55.23016,25.05382],[55.22269,25.05162],[55.21023,25.04586],[55.18974,25.04132],[55.18326,25.03856],[55.1645,25.02519],[55.16142,25.02165],[55.15133,25.00641],[55.1465,24.99536],[55.14012,24.96814],[55.13385,24.95429],[55.12831,24.94523],[55.10901,24.95403],[55.10431,24.94621],[55.09953,24.94953]],[[55.09953,24.94953],[55.09888,24.95009],[55.10377,24.94599],[55.10201,24.94346],[55.10583,24.94785],[55.10916,24.95326],[55.12804,24.94492],[55.12533,24.94055],[55.11898,24.93303],[55.10627,24.92146],[55.10343,24.92024],[55.10262,24.9189],[55.08908,24.91006],[55.03924,24.87873],[55.01936,24.86559],[55.01533,24.86226],[54.94828,24.76823],[54.94122,24.76088],[54.93464,24.75626],[54.92766,24.75285],[54.89807,24.74412],[54.88864,24.73978],[54.83745,24.69986],[54.83026,24.69281],[54.76545,24.61816],[54.76182,24.6169],[54.75973,24.61515],[54.72593,24.61956],[54.72114,24.61935],[54.70956,24.62439],[54.71572,24.62123],[54.71599,24.61994],[54.69773,24.57839],[54.69429,24.55082],[54.69327,24.54728],[54.68613,24.54009],[54.63217,24.46984],[54.62962,24.46598],[54.62618,24.45783],[54.62108,24.45239],[54.61344,24.44903],[54.52098,24.42287],[54.51712,24.42228],[54.49645,24.42272],[54.47553,24.42597],[54.4726,24.42749],[54.46074,24.43661],[54.45483,24.43986],[54.43748,24.4451],[54.42501,24.44357],[54.42134,24.44384],[54.40863,24.44879],[54.40703,24.45007],[54.40324,24.45576],[54.38731,24.44367],[54.3771,24.45401]]],"e611":[[[55.27079,25.20478],[55.29037,25.19424],[55.29353,25.1897],[55.2937,25.18459],[55.29259,25.18363],[55.28452,25.18221],[55.27887,25.17911],[55.2718,25.17338],[55.26355,25.16443],[55.26153,25.15931],[55.26066,25.14095],[55.2578,25.13225],[55.25373,25.12571],[55.24802,25.11913],[55.23753,25.10739],[55.23441,25.10433],[55.23195,25.10357],[55.23134,25.10244],[55.23217,25.10099],[55.23533,25.10042],[55.24201,25.09511],[55.24522,25.09139],[55.2489,25.0848],[55.25005,25.07977],[55.24934,25.05518],[55.24976,25.0502],[55.25287,25.04344],[55.25794,25.03671],[55.25724,25.03442],[55.24066,25.02516],[55.23998,25.02368],[55.25887,25.00336],[55.25907,25.00214],[55.24844,24.99144],[55.24167,24.98139],[55.24045,24.98071],[55.23623,24.98069],[55.21102,24.99169],[55.2013,24.99403],[55.20069,24.99362],[55.19819,24.99724]],[[55.19819,24.99724],[55.20069,24.99362],[55.2013,24.99403],[55.20545,24.99287],[55.19279,24.9947],[55.18232,24.99868],[55.17354,25.0047],[55.16067,25.01703],[55.15618,25.01885],[55.13865,25.01695],[55.10501,25.01806],[55.1002,25.01781],[55.09621,25.01674],[55.09525,25.01753],[55.09602,25.01865],[55.09724,25.01833],[55.09745,25.01697],[55.09132,24.98033],[55.08863,24.97407],[55.08028,24.95984],[55.07376,24.95272],[55.06901,24.94974],[55.06277,24.94723],[54.95978,24.91163],[54.95167,24.90757],[54.94485,24.90225],[54.92922,24.8822],[54.89673,24.85067],[54.87004,24.81235],[54.84794,24.76847],[54.82313,24.73544],[54.78451,24.7015],[54.75391,24.66156],[54.71808,24.62305],[54.69773,24.57839],[54.69429,24.55082],[54.69304,24.54687],[54.68613,24.54009],[54.6493,24.49229],[54.63028,24.4672],[54.62575,24.45716],[54.62039,24.45192],[54.61344,24.44903],[54.51972,24.42255],[54.50224,24.4224],[54.49362,24.42305],[54.47483,24.42621],[54.4569,24.43887],[54.45035,24.44155],[54.43841,24.44492],[54.43353,24.44505],[54.42461,24.44354],[54.42093,24.44397],[54.40863,24.44879],[54.40703,24.45007],[54.40324,24.45576],[54.38743,24.44365],[54.3771,24.45401]]]};
        const COUNTRY_OUTLINES = [{"uae":false,"points":[[56.2606,25.3311],[56.2907,25.3275],[56.3094,25.3013],[56.3491,25.294],[56.3444,25.2665],[56.2931,25.2458],[56.2522,25.2176],[56.2358,25.2112],[56.22,25.2153],[56.2076,25.2208],[56.2084,25.2554],[56.2351,25.2675],[56.2449,25.278],[56.2389,25.2862],[56.2336,25.3125],[56.2606,25.3311]]},{"uae":false,"points":[[56.0774,26.061],[56.0915,26.1065],[56.1577,26.2011],[56.1818,26.246],[56.1919,26.2551],[56.2083,26.2631],[56.2083,26.244],[56.2199,26.2277],[56.2124,26.2078],[56.2199,26.2078],[56.2295,26.2168],[56.2555,26.2181],[56.2669,26.2275],[56.28,26.2231],[56.2918,26.2119],[56.2949,26.1942],[56.3019,26.2053],[56.3174,26.2006],[56.3291,26.2011],[56.3563,26.2191],[56.367,26.2215],[56.3975,26.2139],[56.4041,26.2147],[56.4069,26.2231],[56.3945,26.2392],[56.3678,26.2441],[56.3557,26.2434],[56.3469,26.2386],[56.3313,26.2235],[56.3196,26.2179],[56.3084,26.2215],[56.3159,26.2904],[56.3452,26.2692],[56.3584,26.265],[56.3638,26.2795],[56.3478,26.2974],[56.3223,26.3096],[56.3265,26.3189],[56.344,26.3239],[56.3563,26.3376],[56.3618,26.3495],[56.3605,26.3713],[56.3638,26.386],[56.37,26.386],[56.3836,26.3587],[56.4041,26.3723],[56.4116,26.3649],[56.4065,26.3548],[56.4116,26.345],[56.4211,26.3521],[56.439,26.3376],[56.4622,26.3319],[56.4873,26.3314],[56.4798,26.3519],[56.501,26.3587],[56.5111,26.3335],[56.509,26.3237],[56.4696,26.3239],[56.4528,26.3183],[56.4063,26.2849],[56.4072,26.2791],[56.3986,26.2687],[56.4323,26.2394],[56.4458,26.2352],[56.4653,26.2473],[56.4762,26.2492],[56.4873,26.2352],[56.4688,26.2055],[56.4596,26.2021],[56.4533,26.2215],[56.432,26.2215],[56.4369,26.2053],[56.432,26.1942],[56.4446,26.1824],[56.4729,26.164],[56.4798,26.1458],[56.4574,26.1484],[56.439,26.1601],[56.4246,26.1538],[56.4124,26.1584],[56.405,26.1706],[56.4041,26.1868],[56.3775,26.1737],[56.3789,26.1925],[56.3911,26.2011],[56.3684,26.2045],[56.3436,26.1914],[56.3288,26.1728],[56.3359,26.1601],[56.3309,26.1493],[56.3298,26.1371],[56.3359,26.1116],[56.3447,26.1318],[56.353,26.1426],[56.3638,26.1458],[56.3701,26.1395],[56.3711,26.1278],[56.3638,26.1049],[56.3833,26.0975],[56.473,26.0986],[56.4644,26.0854],[56.4492,26.0736],[56.4183,26.0571],[56.3892,26.0471],[56.3801,26.0382],[56.3836,26.0223],[56.4089,26.0344],[56.4229,26.0231],[56.4233,26.0046],[56.4004,25.9905],[56.4221,25.9566],[56.4533,25.9472],[56.4426,25.9393],[56.439,25.9261],[56.4079,25.9374],[56.3933,25.9359],[56.3836,25.9261],[56.3994,25.9023],[56.3926,25.8804],[56.3638,25.838],[56.3638,25.8069],[56.344,25.7895],[56.3163,25.7496],[56.3018,25.7418],[56.3018,25.7629],[56.2879,25.7416],[56.2738,25.7091],[56.2666,25.6726],[56.2791,25.6274],[56.2215,25.6138],[56.2058,25.6178],[56.1988,25.6253],[56.1888,25.6454],[56.1799,25.6521],[56.1508,25.6588],[56.1451,25.6708],[56.1412,25.7327],[56.1649,25.7522],[56.172,25.7653],[56.1674,25.7777],[56.1441,25.8059],[56.1397,25.823],[56.1445,25.8379],[56.1638,25.8625],[56.1706,25.8768],[56.1747,25.9665],[56.1835,26.0145],[56.1784,26.035],[56.1627,26.0736],[56.1513,26.0748],[56.1006,26.0629],[56.0774,26.061]]},{"uae":false,"points":[[56.3833,24.9782],[56.4054,24.8973],[56.4696,24.7753],[56.4803,24.7651],[56.4935,24.7002],[56.6112,24.4963],[56.6356,24.4714],[56.6921,24.4252],[56.8014,24.303],[56.8231,24.2711],[56.8411,24.2238],[56.9395,24.1159],[57.1515,23.9536],[57.1843,23.9343],[57.3263,23.884],[57.5096,23.8391],[57.5864,23.8074],[57.6452,23.7904],[57.6868,23.7834],[57.7774,23.786],[57.7957,23.7822],[57.8244,23.7476],[57.835,23.7401],[57.8592,23.7341],[57.8877,23.7209],[57.9128,23.7178],[58.0431,23.7246],[58.0868,23.7221],[58.1316,23.7133],[58.2274,23.6791],[58.2824,23.6314],[58.3172,23.6209],[58.3635,23.6155],[58.412,23.6162],[58.453,23.624],[58.4749,23.6315],[58.4837,23.6381],[58.4909,23.6566],[58.5842,23.647],[58.6045,23.6376],[58.6333,23.5853],[58.659,23.5625],[58.6803,23.5625],[58.6946,23.5514],[58.7069,23.5351],[58.7144,23.5351],[58.7206,23.5488],[58.728,23.5284],[58.7349,23.5284],[58.741,23.5421],[58.7495,23.5364],[58.7621,23.5421],[58.7861,23.5121],[58.793,23.4957],[58.7894,23.4806],[58.7974,23.4668],[58.8076,23.4211],[58.8206,23.4018],[58.8792,23.3513],[58.9152,23.3361],[58.9295,23.3181],[58.9465,23.2751],[58.9562,23.2594],[58.9865,23.2325],[59.0017,23.2124],[59.0101,23.1533],[59.0737,23.0932],[59.0879,23.0484],[59.1205,23.0228],[59.1737,22.994],[59.2075,22.9704],[59.2323,22.943],[59.25,22.912],[59.2975,22.7927],[59.3157,22.7795],[59.3518,22.7612],[59.3916,22.7022],[59.3972,22.6861],[59.4107,22.6708],[59.4525,22.6341],[59.4839,22.6188],[59.5068,22.6001],[59.5355,22.5831],[59.5365,22.5726],[59.5304,22.5701],[59.5156,22.5756],[59.5158,22.5615],[59.5231,22.5551],[59.5498,22.5551],[59.6268,22.5798],[59.6535,22.5697],[59.6939,22.5414],[59.7212,22.5414],[59.7285,22.521],[59.728,22.5076],[59.7398,22.4978],[59.759,22.4936],[59.7625,22.4986],[59.7415,22.5247],[59.7458,22.5382],[59.7764,22.5414],[59.8032,22.5347],[59.8249,22.5089],[59.8394,22.4753],[59.8446,22.4453],[59.8249,22.2814],[59.8118,22.2374],[59.7918,22.1981],[59.7347,22.1231],[59.6882,22.0827],[59.6807,22.0651],[59.678,22.0419],[59.6597,21.994],[59.655,21.9457],[59.6453,21.9258],[59.6056,21.9102],[59.5934,21.8928],[59.577,21.8563],[59.4979,21.7563],[59.4676,21.6664],[59.4486,21.6249],[59.355,21.4857],[59.3442,21.4447],[59.3362,21.4377],[59.1953,21.3791],[59.1663,21.3628],[59.0544,21.2771],[58.9192,21.1437],[58.8781,21.0838],[58.8543,21.0656],[58.8386,21.0445],[58.8079,20.9908],[58.7988,20.936],[58.793,20.9274],[58.7349,20.883],[58.739,20.8622],[58.7222,20.848],[58.6803,20.8284],[58.6738,20.8082],[58.659,20.7908],[58.6677,20.7723],[58.6865,20.7595],[58.7013,20.766],[58.7293,20.7868],[58.728,20.7669],[58.7181,20.7536],[58.6999,20.7408],[58.6818,20.7359],[58.6727,20.7464],[58.6665,20.7464],[58.6533,20.7053],[58.6454,20.6911],[58.6045,20.6633],[58.5918,20.6439],[58.5808,20.6185],[58.5733,20.5906],[58.5705,20.5643],[58.5451,20.5164],[58.5313,20.4814],[58.5325,20.4653],[58.5269,20.4577],[58.5186,20.4168],[58.4836,20.4042],[58.4741,20.3964],[58.4675,20.3695],[58.4458,20.3586],[58.4177,20.3596],[58.3591,20.3816],[58.3138,20.3808],[58.2756,20.3685],[58.2787,20.3774],[58.2845,20.382],[58.2796,20.3848],[58.2243,20.3964],[58.2029,20.4047],[58.2005,20.4244],[58.2134,20.4653],[58.2132,20.4527],[58.2173,20.4416],[58.2346,20.4237],[58.2385,20.4438],[58.2283,20.4888],[58.2513,20.5292],[58.2616,20.5581],[58.2642,20.5876],[58.2551,20.6093],[58.2349,20.6157],[58.2057,20.6133],[58.1763,20.6047],[58.1442,20.5852],[58.1035,20.5751],[58.0908,20.5668],[58.0845,20.5581],[58.0672,20.5111],[58.0666,20.4998],[58.0759,20.48],[58.0676,20.4725],[58.0308,20.4619],[57.9944,20.4423],[57.9707,20.4212],[57.9558,20.3996],[57.9534,20.3864],[57.9566,20.3769],[57.9707,20.3619],[57.9739,20.3523],[57.9666,20.3302],[57.9487,20.3176],[57.905,20.3008],[57.8884,20.2907],[57.8705,20.277],[57.8561,20.2606],[57.8449,20.2312],[57.8237,20.2011],[57.823,20.1767],[57.842,20.1361],[57.848,20.1118],[57.8317,20.0753],[57.8163,20.0207],[57.8137,19.977],[57.7904,19.924],[57.7737,19.8679],[57.7621,19.843],[57.6989,19.7544],[57.6892,19.7282],[57.6934,19.6975],[57.7168,19.6668],[57.72,19.6531],[57.7189,19.608],[57.7066,19.5688],[57.7044,19.5487],[57.7118,19.5295],[57.7603,19.4541],[57.7678,19.4374],[57.7739,19.4097],[57.7738,19.3829],[57.7691,19.3576],[57.7522,19.3116],[57.7483,19.291],[57.7507,19.2681],[57.7708,19.2169],[57.7805,19.2011],[57.8057,19.173],[57.8119,19.1569],[57.803,19.1151],[57.802,19.0948],[57.8399,19.03],[57.8401,19.0153],[57.8157,18.9918],[57.7971,18.9792],[57.7523,18.973],[57.7319,18.9538],[57.7097,18.944],[57.5015,18.9537],[57.2075,18.91],[57.0838,18.8764],[56.9151,18.8103],[56.8504,18.7658],[56.8078,18.7456],[56.7847,18.7286],[56.7747,18.7072],[56.7664,18.6968],[56.6597,18.5954],[56.6411,18.5593],[56.6369,18.5119],[56.6443,18.4676],[56.6411,18.4549],[56.6266,18.4359],[56.6123,18.3996],[56.6096,18.3891],[56.6096,18.3475],[56.6006,18.3054],[56.5488,18.1898],[56.5637,18.1702],[56.5613,18.1492],[56.5472,18.1297],[56.5276,18.1147],[56.4626,18.0844],[56.432,18.0322],[56.4041,18.0191],[56.3577,17.9698],[56.355,17.9623],[56.3563,17.94],[56.3449,17.9378],[56.1885,17.9571],[56.1682,17.9541],[56.1384,17.9406],[56.1162,17.9366],[56.0311,17.9434],[56.0108,17.9404],[55.9461,17.9155],[55.9094,17.9066],[55.6535,17.8953],[55.5529,17.8703],[55.5225,17.8664],[55.5066,17.854],[55.4868,17.854],[55.4452,17.841],[55.4317,17.8247],[55.4173,17.7852],[55.408,17.7687],[55.3887,17.7443],[55.3695,17.6964],[55.3557,17.6816],[55.2632,17.6077],[55.235,17.5588],[55.2282,17.5388],[55.2254,17.5154],[55.2295,17.4886],[55.2401,17.4752],[55.2738,17.4574],[55.2932,17.4377],[55.3008,17.4168],[55.3011,17.3712],[55.2942,17.3521],[55.2534,17.2991],[55.2512,17.29],[55.2507,17.2636],[55.2648,17.2548],[55.2603,17.2343],[55.2547,17.2287],[55.2192,17.2104],[55.2093,17.1935],[55.2051,17.1762],[55.1955,17.1608],[55.1987,17.1557],[55.1892,17.1448],[55.1589,17.1358],[55.1436,17.1278],[55.1248,17.0925],[55.1126,17.0869],[55.0718,17.0422],[55.0269,17.0111],[55.0207,17.0111],[55.0109,17.0263],[54.9992,17.0197],[54.987,17.0054],[54.9754,16.9975],[54.9313,16.9871],[54.917,16.9907],[54.9014,16.9749],[54.8828,16.9691],[54.8418,16.9639],[54.8084,16.9515],[54.7918,16.9514],[54.7805,16.9639],[54.7691,16.9579],[54.7507,16.9605],[54.7394,16.9565],[54.7053,16.9776],[54.6979,16.9702],[54.6853,17.0069],[54.6741,17.0198],[54.6331,17.0269],[54.5921,17.0385],[54.5477,17.0316],[54.4993,17.0385],[54.4617,17.0248],[54.4146,17.0378],[54.39,17.0395],[54.3695,17.0248],[54.3504,17.0317],[54.1641,17.0111],[54.085,17.0111],[54.0676,17.0067],[54.0127,16.9776],[54.009,16.9687],[54.0127,16.946],[54.0095,16.9374],[53.9811,16.9088],[53.9559,16.9039],[53.9102,16.9013],[53.8307,16.8876],[53.7713,16.8626],[53.7532,16.8677],[53.7093,16.836],[53.687,16.8136],[53.6693,16.7841],[53.6154,16.7579],[53.5827,16.7499],[53.423,16.7468],[53.3386,16.7348],[53.1753,16.6845],[53.0903,16.6424],[52.8016,17.2674],[52.791,17.2812],[52.7739,17.2871],[52.7362,17.2892],[52.7215,17.2982],[52.7301,17.2999],[51.9786,18.9956],[54.9784,19.9954],[55.6376,21.979],[55.637,22.0019],[55.6267,22.0238],[55.1868,22.7036],[55.1976,22.8495],[55.1913,22.9955],[55.1948,23.0251],[55.2259,23.1213],[55.3211,23.2751],[55.3432,23.3363],[55.3641,23.436],[55.3753,23.4693],[55.394,23.4952],[55.4315,23.5329],[55.4453,23.5523],[55.4783,23.6764],[55.4874,23.6933],[55.5341,23.7568],[55.5383,23.77],[55.5351,23.8459],[55.5306,23.8747],[55.5146,23.8966],[55.4783,23.9166],[55.4616,23.9306],[55.4528,23.9486],[55.4568,23.9632],[55.4998,23.9706],[55.5423,23.9854],[55.5911,24.01],[55.6183,24.0201],[55.6469,24.025],[55.728,24.0196],[55.7624,24.0281],[55.7885,24.0096],[55.8071,24.0075],[55.9235,24.0511],[55.9868,24.0654],[55.9979,24.0813],[55.9607,24.1424],[55.949,24.1848],[55.9332,24.2207],[55.9032,24.2322],[55.8472,24.2114],[55.8303,24.2123],[55.7677,24.2249],[55.7557,24.2303],[55.7541,24.2455],[55.7621,24.263],[55.8074,24.3408],[55.8109,24.3892],[55.8086,24.3976],[55.7746,24.4259],[55.7714,24.4411],[55.7737,24.4952],[55.7612,24.5374],[55.7598,24.5585],[55.784,24.5863],[55.7902,24.6199],[55.8182,24.6434],[55.8149,24.6627],[55.7948,24.7039],[55.7927,24.7223],[55.797,24.7784],[55.7887,24.8552],[55.7991,24.8861],[55.8294,24.9212],[55.8622,24.9485],[55.897,24.9686],[55.9354,24.9777],[55.9784,24.9718],[56.0056,24.9562],[56.017,24.9266],[56.0293,24.8612],[56.0053,24.877],[55.9784,24.8861],[55.9609,24.8812],[55.9576,24.8687],[55.9648,24.8539],[56.0021,24.823],[56.0315,24.7541],[56.0621,24.7318],[56.0991,24.7305],[56.1183,24.7354],[56.1273,24.7457],[56.1333,24.7628],[56.1548,24.7867],[56.1712,24.824],[56.1863,24.8302],[56.2237,24.8345],[56.2417,24.8424],[56.2803,24.877],[56.3083,24.8952],[56.3136,24.9051],[56.3193,24.9625],[56.329,24.9727],[56.3833,24.9782]]},{"uae":true,"points":[[56.2791,25.6274],[56.3003,25.6162],[56.34,25.6046],[56.348,25.5931],[56.37,25.5257],[56.3638,25.4333],[56.3683,25.3963],[56.3592,25.3764],[56.3602,25.3673],[56.3825,25.3269],[56.3836,25.3135],[56.366,25.2092],[56.362,25.0573],[56.3833,24.9782],[56.329,24.9727],[56.3193,24.9625],[56.3136,24.9051],[56.3083,24.8952],[56.2803,24.877],[56.2417,24.8424],[56.2237,24.8345],[56.1863,24.8302],[56.1712,24.824],[56.1548,24.7867],[56.1333,24.7628],[56.1273,24.7457],[56.1183,24.7354],[56.0991,24.7305],[56.0621,24.7318],[56.0315,24.7541],[56.0021,24.823],[55.9648,24.8539],[55.9576,24.8687],[55.9609,24.8812],[55.9784,24.8861],[56.0053,24.877],[56.0293,24.8612],[56.017,24.9266],[56.0056,24.9562],[55.9784,24.9718],[55.9354,24.9777],[55.897,24.9686],[55.8622,24.9485],[55.8294,24.9212],[55.7991,24.8861],[55.7887,24.8552],[55.797,24.7784],[55.7927,24.7223],[55.7948,24.7039],[55.8149,24.6627],[55.8182,24.6434],[55.7902,24.6199],[55.784,24.5863],[55.7598,24.5585],[55.7612,24.5374],[55.7737,24.4952],[55.7714,24.4411],[55.7746,24.4259],[55.8011,24.4065],[55.8086,24.3976],[55.8109,24.3892],[55.8074,24.3408],[55.7621,24.263],[55.7541,24.2455],[55.7557,24.2303],[55.7677,24.2249],[55.8303,24.2123],[55.8472,24.2114],[55.9032,24.2322],[55.9332,24.2207],[55.949,24.1848],[55.9607,24.1424],[55.9979,24.0813],[55.9868,24.0654],[55.9235,24.0511],[55.8071,24.0075],[55.7885,24.0096],[55.7624,24.0281],[55.728,24.0196],[55.6469,24.025],[55.6183,24.0201],[55.5911,24.01],[55.5423,23.9854],[55.4998,23.9706],[55.4568,23.9632],[55.4528,23.9486],[55.4616,23.9306],[55.4783,23.9166],[55.5146,23.8966],[55.5306,23.8747],[55.5351,23.8459],[55.5383,23.77],[55.5341,23.7568],[55.4874,23.6933],[55.4783,23.6764],[55.4453,23.5523],[55.4315,23.5329],[55.394,23.4952],[55.3753,23.4693],[55.3641,23.436],[55.3432,23.3363],[55.3211,23.2751],[55.2259,23.1213],[55.1948,23.0251],[55.1913,22.9955],[55.1976,22.8495],[55.1868,22.7036],[55.1204,22.6234],[55.1053,22.6209],[53.0218,22.8771],[52.5831,22.9311],[52.5585,22.9386],[52.5385,22.9548],[52.4848,23.0183],[51.5935,24.0783],[51.5785,24.1018],[51.5732,24.1278],[51.5755,24.2177],[51.5693,24.2562],[51.5907,24.2844],[51.5916,24.3286],[51.574,24.3644],[51.5938,24.3849],[51.6024,24.3679],[51.6238,24.3393],[51.6279,24.3197],[51.6279,24.262],[51.6345,24.2269],[51.6487,24.2186],[51.6629,24.2328],[51.6726,24.2781],[51.6893,24.2347],[51.7007,24.2219],[51.7183,24.2231],[51.7236,24.2278],[51.7249,24.2326],[51.7209,24.2347],[51.7401,24.2775],[51.7588,24.2905],[51.7795,24.262],[51.7822,24.2404],[51.772,24.1763],[51.7734,24.1532],[51.7857,24.1037],[51.7878,24.0486],[51.7992,24.0184],[51.8094,24.0007],[51.8333,23.9949],[51.8818,23.9939],[51.8936,23.9904],[51.9287,23.9647],[51.9364,23.9647],[51.9391,23.9692],[51.9334,23.9771],[51.9314,23.988],[51.9529,23.9909],[52.0169,23.9897],[52.0239,23.9879],[52.0364,23.9771],[52.0674,23.9634],[52.1179,23.9709],[52.1356,23.9665],[52.1455,23.972],[52.1555,23.9665],[52.1711,23.9734],[52.2244,23.974],[52.241,23.9796],[52.2791,24.0014],[52.3278,24.0039],[52.3411,24.0075],[52.3781,24.038],[52.4281,24.0526],[52.4442,24.0627],[52.4566,24.0847],[52.487,24.0966],[52.5325,24.1318],[52.5746,24.1521],[52.5807,24.1994],[52.6003,24.2095],[52.6184,24.2037],[52.6341,24.1899],[52.6701,24.1447],[52.6813,24.1408],[52.6887,24.1486],[52.6974,24.1522],[52.7201,24.1515],[52.7827,24.1379],[52.8276,24.1522],[52.8392,24.152],[52.862,24.1447],[52.9471,24.1379],[52.9922,24.1522],[52.9969,24.1559],[52.9998,24.1657],[53.0059,24.1658],[53.0488,24.13],[53.0672,24.1219],[53.1072,24.1379],[53.1465,24.1213],[53.1634,24.1248],[53.1497,24.1322],[53.1424,24.1658],[53.1653,24.1703],[53.1916,24.1594],[53.2156,24.1415],[53.2318,24.1248],[53.2456,24.1042],[53.2538,24.0988],[53.3091,24.0958],[53.4458,24.1198],[53.4788,24.0937],[53.5078,24.0915],[53.5193,24.0969],[53.5374,24.0843],[53.5574,24.0764],[53.5744,24.0544],[53.5813,24.0485],[53.5896,24.0471],[53.6121,24.049],[53.6292,24.057],[53.657,24.0485],[53.7028,24.0705],[53.7321,24.0627],[53.8538,24.062],[53.8789,24.0648],[53.8898,24.0733],[53.9512,24.1037],[54.0143,24.1133],[54.0342,24.1227],[54.0552,24.1264],[54.0816,24.1379],[54.1226,24.1447],[54.1537,24.1653],[54.1701,24.1811],[54.1771,24.1962],[54.187,24.2036],[54.2528,24.2211],[54.3059,24.2568],[54.315,24.2582],[54.323,24.2707],[54.342,24.2698],[54.3826,24.2546],[54.3901,24.2659],[54.4273,24.2921],[54.446,24.3161],[54.4856,24.3883],[54.48,24.4134],[54.4832,24.4251],[54.4993,24.4327],[54.4856,24.4395],[54.4856,24.447],[54.5012,24.4456],[54.5257,24.4352],[54.5403,24.4327],[54.5339,24.4453],[54.5169,24.4624],[54.5134,24.4743],[54.5586,24.4577],[54.5681,24.447],[54.5744,24.447],[54.5713,24.4733],[54.5525,24.4816],[54.4993,24.4879],[54.4407,24.5239],[54.4173,24.529],[54.4173,24.5351],[54.4417,24.5457],[54.4519,24.5565],[54.457,24.5419],[54.4651,24.5351],[54.4624,24.5454],[54.4658,24.5543],[54.4788,24.5699],[54.4856,24.5699],[54.4935,24.5423],[54.5129,24.5153],[54.5374,24.4984],[54.5613,24.5016],[54.5403,24.5159],[54.5818,24.5084],[54.5989,24.529],[54.6364,24.5978],[54.6198,24.6043],[54.6122,24.6132],[54.6159,24.6212],[54.633,24.6245],[54.6434,24.6306],[54.6521,24.6584],[54.6706,24.6661],[54.6706,24.6723],[54.6619,24.6781],[54.6502,24.7139],[54.6555,24.7211],[54.6405,24.7326],[54.6433,24.7487],[54.6525,24.758],[54.6917,24.7822],[54.707,24.8039],[54.7394,24.7896],[54.7542,24.7924],[54.7686,24.8015],[54.7736,24.8148],[54.76,24.8306],[54.8688,24.8887],[54.9681,24.9586],[55.0059,24.9699],[55.05,24.9934],[55.0446,25.0139],[55.0776,25.0203],[55.0823,25.0168],[55.1569,25.0967],[55.259,25.2153],[55.2642,25.2312],[55.2634,25.2449],[55.2824,25.2607],[55.2983,25.2585],[55.3133,25.2389],[55.3184,25.2253],[55.3142,25.2121],[55.3011,25.1937],[55.3289,25.2015],[55.3342,25.2192],[55.3265,25.2412],[55.3037,25.283],[55.3394,25.3214],[55.3482,25.3248],[55.3633,25.324],[55.3587,25.3366],[55.3594,25.3486],[55.3655,25.3586],[55.377,25.365],[55.3871,25.3571],[55.4072,25.3727],[55.439,25.4128],[55.4452,25.4128],[55.4496,25.4006],[55.4553,25.3999],[55.4657,25.4196],[55.4725,25.4128],[55.4861,25.4499],[55.4956,25.4661],[55.5066,25.4748],[55.4942,25.4808],[55.5134,25.5089],[55.5247,25.5426],[55.5357,25.5624],[55.551,25.5786],[55.5681,25.5847],[55.5422,25.5425],[55.5482,25.5295],[55.5637,25.5237],[55.6263,25.5363],[55.6326,25.5442],[55.6569,25.5977],[55.6834,25.6235],[55.6995,25.6347],[55.7339,25.6468],[55.7595,25.6797],[55.7705,25.6872],[55.7922,25.692],[55.8035,25.6974],[55.8128,25.7065],[55.8425,25.7138],[55.8781,25.7401],[55.9325,25.8026],[55.9597,25.8237],[55.9372,25.7767],[55.9413,25.7707],[55.9485,25.7689],[55.9523,25.7721],[55.966,25.8342],[55.9723,25.8428],[56.0144,25.8789],[56.0308,25.9009],[56.041,25.9335],[56.0342,25.9335],[56.0247,25.9164],[56.0076,25.9069],[56.0337,25.9464],[56.0553,25.9888],[56.0774,26.061],[56.1006,26.0629],[56.1513,26.0748],[56.1627,26.0736],[56.1784,26.035],[56.1835,26.0145],[56.1747,25.9665],[56.1706,25.8768],[56.1638,25.8625],[56.1445,25.8379],[56.1397,25.823],[56.1441,25.8059],[56.1674,25.7777],[56.172,25.7653],[56.1649,25.7522],[56.1412,25.7327],[56.1451,25.6708],[56.1508,25.6588],[56.1799,25.6521],[56.1888,25.6454],[56.1988,25.6253],[56.2058,25.6178],[56.2215,25.6138],[56.2791,25.6274]]},{"uae":true,"points":[[56.263,25.2492],[56.2596,25.276],[56.2651,25.2812],[56.2738,25.2813],[56.2883,25.2719],[56.283,25.2555],[56.263,25.2492]]},{"uae":true,"points":[[54.1908,24.2272],[54.1808,24.2451],[54.1341,24.2604],[54.1126,24.2717],[54.1016,24.2978],[54.1152,24.3185],[54.137,24.3269],[54.1883,24.2775],[54.1989,24.2531],[54.1908,24.2272]]},{"uae":true,"points":[[54.3826,24.4395],[54.3348,24.4532],[54.3348,24.4689],[54.3753,24.5036],[54.3894,24.5227],[54.3963,24.5227],[54.3894,24.5016],[54.3967,24.4835],[54.4143,24.4706],[54.4514,24.4532],[54.4697,24.4365],[54.4706,24.425],[54.4567,24.4208],[54.4304,24.4252],[54.3826,24.4395]]},{"uae":true,"points":[[54.2664,24.2945],[54.2573,24.2877],[54.2393,24.2812],[54.2222,24.2845],[54.2051,24.3029],[54.1831,24.315],[54.1795,24.3214],[54.1846,24.3371],[54.1919,24.3462],[54.2038,24.3537],[54.218,24.358],[54.2324,24.3576],[54.2512,24.3266],[54.2734,24.3029],[54.2664,24.2945]]},{"uae":true,"points":[[54.3259,24.373],[54.3353,24.364],[54.3361,24.3503],[54.3254,24.3213],[54.3089,24.3139],[54.2791,24.3644],[54.2972,24.3629],[54.3114,24.3553],[54.3099,24.3652],[54.2952,24.3752],[54.292,24.3845],[54.3049,24.3859],[54.3259,24.373]]},{"uae":false,"points":[[50.8079,24.7466],[50.881,24.6364],[50.9286,24.5872],[50.9789,24.5677],[51.0389,24.5599],[51.0955,24.5602],[51.1475,24.5763],[51.2153,24.6258],[51.2176,24.6177],[51.2688,24.6245],[51.2952,24.6026],[51.3064,24.6108],[51.3063,24.5941],[51.3024,24.5866],[51.2903,24.5785],[51.2922,24.5678],[51.2996,24.5562],[51.2966,24.5219],[51.3024,24.5172],[51.3201,24.5227],[51.3337,24.5321],[51.3611,24.5761],[51.3879,24.5971],[51.3958,24.6083],[51.3953,24.6313],[51.41,24.6243],[51.4439,24.6197],[51.4553,24.5942],[51.4831,24.5922],[51.4983,24.5836],[51.4983,24.5761],[51.4437,24.5548],[51.4362,24.5388],[51.4323,24.5388],[51.4095,24.5159],[51.3953,24.4879],[51.3362,24.4479],[51.3064,24.406],[51.2996,24.3644],[51.2997,24.3463],[51.2804,24.3436],[51.2786,24.3405],[51.2788,24.3078],[51.2822,24.303],[51.345,24.2978],[51.3678,24.303],[51.3978,24.3215],[51.4129,24.3235],[51.479,24.3109],[51.4969,24.2983],[51.5261,24.2683],[51.5693,24.2562],[51.5755,24.2177],[51.5732,24.1278],[51.5785,24.1018],[51.5935,24.0783],[52.5385,22.9548],[52.5585,22.9386],[52.5831,22.9311],[55.1053,22.6209],[55.1204,22.6234],[55.1868,22.7036],[55.6267,22.0238],[55.637,22.0019],[55.6376,21.979],[54.9784,19.9954],[51.9786,18.9956],[49.1288,18.6121],[49.0358,18.5797],[48.1844,18.1639],[48.1619,18.1489],[47.589,17.4633],[47.5721,17.4323],[47.458,17.1309],[47.4276,17.0918],[47.1909,16.9589],[47.1613,16.9474],[47.1288,16.943],[46.983,16.9491],[46.9703,16.9568],[46.7472,17.2548],[46.7101,17.2754],[46.3226,17.2241],[45.4304,17.312],[45.3847,17.3265],[45.2221,17.4174],[45.1654,17.4284],[44.6465,17.4318],[44.6246,17.4272],[44.562,17.4045],[44.5338,17.4029],[44.4652,17.4165],[44.4041,17.4187],[44.3074,17.409],[44.2306,17.3919],[44.2115,17.3906],[44.1694,17.4023],[44.149,17.4048],[44.1343,17.3947],[44.1197,17.3699],[44.1045,17.352],[44.0853,17.3434],[44.0594,17.3471],[44.021,17.366],[44.0039,17.3678],[43.9823,17.3568],[43.9543,17.32],[43.9387,17.3052],[43.9151,17.3018],[43.9033,17.3043],[43.894,17.3122],[43.8901,17.3202],[43.8926,17.351],[43.8867,17.3537],[43.8632,17.347],[43.8062,17.3496],[43.7688,17.3455],[43.7506,17.3457],[43.7306,17.3524],[43.6893,17.3838],[43.6195,17.4588],[43.5771,17.483],[43.5034,17.5135],[43.4871,17.5175],[43.4531,17.5188],[43.435,17.5229],[43.4129,17.52],[43.391,17.512],[43.3031,17.459],[43.2159,17.3872],[43.165,17.3259],[43.2222,17.3078],[43.2418,17.2934],[43.2522,17.272],[43.2486,17.2519],[43.2262,17.2413],[43.2033,17.2363],[43.1769,17.2255],[43.1562,17.2097],[43.1501,17.19],[43.151,17.1669],[43.1453,17.1466],[43.1243,17.107],[43.1184,17.0862],[43.136,17.0314],[43.1359,17.0096],[43.1087,16.927],[43.1126,16.91],[43.1337,16.871],[43.1458,16.8345],[43.1573,16.8254],[43.1944,16.8155],[43.2047,16.8077],[43.2115,16.7969],[43.2128,16.7839],[43.2086,16.7734],[43.1829,16.758],[43.1685,16.7372],[43.1707,16.7235],[43.1798,16.7082],[43.1861,16.6833],[43.18,16.6646],[43.1629,16.6615],[43.0978,16.6778],[43.0849,16.6726],[43.08,16.6588],[43.0746,16.6188],[43.0488,16.5535],[43.0363,16.5363],[42.9709,16.4958],[42.9068,16.4794],[42.9029,16.4663],[42.9068,16.4349],[42.8982,16.4189],[42.8725,16.4016],[42.7895,16.371],[42.7883,16.4099],[42.7813,16.4202],[42.7949,16.4528],[42.7883,16.4719],[42.7398,16.5246],[42.7287,16.5472],[42.7249,16.5664],[42.7259,16.6102],[42.7376,16.6528],[42.7373,16.6711],[42.7192,16.6754],[42.7259,16.6828],[42.7139,16.6937],[42.7039,16.7091],[42.7015,16.7233],[42.7124,16.7306],[42.7063,16.7406],[42.6782,16.7647],[42.6358,16.8152],[42.5969,16.8368],[42.5869,16.838],[42.5759,16.8323],[42.5418,16.878],[42.5557,16.9221],[42.5485,16.9381],[42.5486,16.9872],[42.5442,17.0043],[42.5249,17.015],[42.5207,17.0282],[42.5127,17.037],[42.4597,17.0385],[42.4475,17.049],[42.4251,17.0931],[42.4108,17.1557],[42.4017,17.1635],[42.3567,17.1824],[42.3592,17.1652],[42.384,17.121],[42.3638,17.1087],[42.3739,17.0433],[42.363,17.0248],[42.3573,17.0456],[42.3567,17.1142],[42.3391,17.1736],[42.3216,17.3093],[42.3107,17.351],[42.3167,17.4008],[42.3152,17.4221],[42.3079,17.4443],[42.3015,17.4536],[42.2736,17.4599],[42.2686,17.4648],[42.2606,17.4851],[42.1528,17.5738],[42.1438,17.5766],[42.1409,17.5712],[42.1035,17.6275],[42.0935,17.6521],[42.0862,17.6554],[42.0635,17.6509],[42.0532,17.6532],[42.0438,17.6743],[42.0005,17.7175],[41.9924,17.7127],[41.9793,17.7106],[41.939,17.7619],[41.9287,17.7672],[41.8695,17.8205],[41.8478,17.812],[41.8104,17.8369],[41.7876,17.8336],[41.7783,17.8598],[41.7192,17.9092],[41.6773,17.9606],[41.6709,17.9775],[41.6753,18.0013],[41.6737,18.0093],[41.6536,18.0153],[41.6511,18.039],[41.6089,18.0752],[41.5935,18.0959],[41.6026,18.1147],[41.578,18.1464],[41.5752,18.1594],[41.5708,18.1652],[41.562,18.1682],[41.5564,18.1743],[41.561,18.1898],[41.5213,18.1967],[41.5281,18.2072],[41.5337,18.2104],[41.5275,18.2223],[41.5186,18.228],[41.5072,18.2283],[41.4933,18.2239],[41.5046,18.243],[41.5056,18.2518],[41.5002,18.2587],[41.5064,18.2722],[41.5005,18.279],[41.4722,18.2792],[41.4754,18.2929],[41.472,18.312],[41.4509,18.356],[41.4397,18.4106],[41.4358,18.47],[41.433,18.4743],[41.4158,18.4815],[41.4115,18.5058],[41.3698,18.5358],[41.3633,18.5587],[41.3557,18.569],[41.3402,18.5756],[41.3283,18.5876],[41.3078,18.5734],[41.2969,18.5773],[41.2754,18.592],[41.2673,18.6013],[41.2406,18.6579],[41.2102,18.6979],[41.2122,18.731],[41.236,18.7966],[41.2395,18.817],[41.249,18.8342],[41.2395,18.8483],[41.2122,18.862],[41.1712,18.8716],[41.1603,18.9089],[41.1365,18.9365],[41.1372,18.9577],[41.1433,18.9775],[41.1567,19.0039],[41.1637,19.043],[41.1765,19.0674],[41.1678,19.0822],[41.1494,19.0937],[41.0864,19.1136],[41.0686,19.1254],[41.0584,19.153],[41.0402,19.1835],[41.0407,19.1946],[41.0482,19.2177],[41.0361,19.2646],[41.0178,19.274],[41.0091,19.304],[40.9983,19.3149],[40.9829,19.3227],[40.9559,19.3433],[40.959,19.3586],[40.9567,19.3686],[40.947,19.3842],[40.9377,19.4194],[40.9383,19.4306],[40.9592,19.456],[40.9522,19.4641],[40.9546,19.4748],[40.9447,19.5057],[40.8591,19.5345],[40.8355,19.5466],[40.7847,19.5963],[40.7604,19.6087],[40.7604,19.6149],[40.7713,19.6135],[40.7944,19.6013],[40.8006,19.6422],[40.798,19.6923],[40.7909,19.7141],[40.7449,19.777],[40.7254,19.7893],[40.674,19.795],[40.6541,19.7943],[40.645,19.7847],[40.6566,19.7595],[40.6416,19.7712],[40.6287,19.7921],[40.6195,19.821],[40.6052,19.8295],[40.5645,19.8859],[40.527,19.9103],[40.5405,19.9439],[40.5345,19.9618],[40.5226,19.9725],[40.4922,19.9848],[40.4456,20.0097],[40.4364,20.0233],[40.4185,20.0312],[40.3936,20.0643],[40.3338,20.0795],[40.3135,20.0907],[40.2678,20.1253],[40.2321,20.1636],[40.2388,20.178],[40.2219,20.189],[40.1648,20.2004],[40.125,20.2411],[40.126,20.2456],[40.0838,20.2792],[40.0676,20.2865],[40.0452,20.2861],[40.0003,20.2751],[39.992,20.2667],[39.968,20.2751],[39.9253,20.2994],[39.9031,20.3083],[39.9043,20.2956],[39.9102,20.2885],[39.9471,20.2622],[39.9407,20.2592],[39.9232,20.2636],[39.8254,20.3201],[39.8113,20.3315],[39.7601,20.3508],[39.7446,20.3812],[39.6736,20.4362],[39.6465,20.4616],[39.5871,20.5522],[39.5674,20.5677],[39.5674,20.5751],[39.5853,20.5759],[39.5911,20.5803],[39.5947,20.5888],[39.5794,20.5914],[39.5667,20.5983],[39.5435,20.6192],[39.537,20.6303],[39.5264,20.6707],[39.4929,20.7062],[39.4899,20.7229],[39.506,20.7464],[39.4575,20.7595],[39.4646,20.746],[39.4779,20.739],[39.4583,20.7449],[39.4363,20.7567],[39.4232,20.7717],[39.4302,20.7874],[39.4209,20.7917],[39.4168,20.7978],[39.4233,20.8141],[39.4354,20.8008],[39.4575,20.7943],[39.4487,20.8273],[39.4373,20.8258],[39.4302,20.8284],[39.4168,20.8465],[39.4113,20.8469],[39.4097,20.8284],[39.3597,20.8626],[39.3391,20.8874],[39.3408,20.9103],[39.3526,20.8989],[39.3596,20.8967],[39.3618,20.9035],[39.3584,20.9154],[39.3528,20.9199],[39.3278,20.9318],[39.2971,20.924],[39.2624,20.9831],[39.259,21.0239],[39.2557,21.0329],[39.242,21.0417],[39.2378,21.0629],[39.1854,21.0972],[39.1743,21.1089],[39.1565,21.1675],[39.1702,21.1915],[39.1257,21.2604],[39.112,21.2682],[39.0807,21.315],[39.1599,21.3798],[39.1711,21.4041],[39.1724,21.436],[39.1647,21.4649],[39.1497,21.4801],[39.1497,21.4857],[39.1604,21.4945],[39.1589,21.5078],[39.1428,21.5409],[39.1301,21.5196],[39.1198,21.5169],[39.1104,21.5281],[39.1012,21.5484],[39.1087,21.5546],[39.0923,21.5766],[39.0887,21.6059],[39.0881,21.6645],[39.0774,21.6916],[39.0794,21.7064],[39.0982,21.7128],[39.1035,21.7186],[39.1086,21.7321],[39.1091,21.7478],[39.1012,21.76],[39.0884,21.7305],[39.0807,21.7258],[39.0667,21.7252],[39.0603,21.7464],[39.0454,21.7587],[39.0404,21.7668],[39.033,21.801],[39.0193,21.8078],[39.0125,21.8221],[38.9786,21.8621],[38.9496,21.9219],[38.9313,22.0061],[38.9327,22.0252],[38.9591,22.0344],[38.9862,22.0022],[39.0057,22.002],[39.0125,22.0543],[39.033,22.0722],[39.0444,22.1308],[39.0466,22.1511],[39.0404,22.1511],[39.0261,22.1169],[39.0193,22.1316],[39.033,22.1678],[39.033,22.2088],[39.0404,22.2358],[39.0733,22.2711],[39.0835,22.3135],[39.1087,22.3422],[39.1223,22.3702],[39.1428,22.3906],[39.1428,22.4032],[39.1374,22.4147],[39.1276,22.4212],[39.1149,22.4186],[39.1082,22.4089],[39.1012,22.3804],[39.0948,22.3702],[39.0703,22.3658],[39.0692,22.3945],[39.0821,22.4363],[39.0742,22.491],[39.0815,22.5468],[39.074,22.5742],[39.0386,22.6227],[39.0125,22.6787],[38.9857,22.7243],[38.9883,22.7364],[39.0147,22.759],[39.013,22.7668],[38.965,22.8163],[38.9455,22.8312],[38.9368,22.8264],[38.9647,22.7947],[38.9714,22.7639],[38.9783,22.7537],[38.9709,22.7469],[38.9577,22.775],[38.9299,22.815],[38.9026,22.8432],[38.851,22.9297],[38.8512,22.9433],[38.8804,22.9285],[38.9129,22.862],[38.9414,22.8505],[38.951,22.852],[38.9588,22.8591],[38.9647,22.8704],[38.9543,22.8819],[38.9373,22.9121],[38.9115,22.9285],[38.8939,22.9652],[38.8511,22.978],[38.8343,22.9865],[38.8142,22.9827],[38.7996,22.9987],[38.7791,23.0412],[38.7902,23.0513],[38.8044,23.0792],[38.8064,23.0932],[38.7983,23.1496],[38.7867,23.1546],[38.7776,23.1393],[38.7651,23.1611],[38.7477,23.183],[38.7293,23.2163],[38.7114,23.2357],[38.7039,23.2578],[38.6917,23.273],[38.6889,23.2865],[38.6803,23.3038],[38.6804,23.3183],[38.6729,23.3482],[38.6465,23.4007],[38.6289,23.5079],[38.6047,23.5354],[38.6002,23.5682],[38.5779,23.5566],[38.568,23.5625],[38.5599,23.5625],[38.5609,23.5457],[38.5703,23.5369],[38.5955,23.5284],[38.5955,23.5215],[38.562,23.5244],[38.5401,23.5432],[38.5392,23.5919],[38.4948,23.6446],[38.4644,23.7361],[38.4526,23.784],[38.437,23.8021],[38.3996,23.8141],[38.3901,23.8241],[38.3775,23.856],[38.3653,23.8704],[38.3327,23.8794],[38.3191,23.8864],[38.3093,23.8934],[38.2996,23.9102],[38.2833,23.9278],[38.2589,23.9448],[38.2221,23.9526],[38.1854,23.9759],[38.1656,23.9929],[38.1466,24.0149],[38.0791,24.0704],[38.0629,24.076],[38.0457,24.0674],[37.9353,24.139],[37.9411,24.151],[37.9584,24.1621],[37.9831,24.1657],[37.9733,24.1747],[37.9395,24.1614],[37.9322,24.1742],[37.9438,24.1914],[37.9479,24.207],[37.9373,24.2109],[37.9307,24.2034],[37.9184,24.2012],[37.9126,24.1915],[37.9183,24.1863],[37.9215,24.1773],[37.9239,24.1555],[37.9181,24.1496],[37.896,24.1572],[37.8656,24.1499],[37.7676,24.2214],[37.7587,24.2416],[37.7104,24.2665],[37.6761,24.2912],[37.641,24.2917],[37.626,24.2814],[37.6227,24.2682],[37.6284,24.248],[37.5858,24.2467],[37.5752,24.2616],[37.5457,24.2744],[37.5227,24.2677],[37.5006,24.2887],[37.4647,24.3396],[37.4294,24.3673],[37.418,24.401],[37.4279,24.4211],[37.455,24.4069],[37.4632,24.4225],[37.4567,24.4412],[37.3192,24.6242],[37.2285,24.7377],[37.2271,24.7654],[37.2313,24.7826],[37.2271,24.7995],[37.2197,24.8028],[37.2068,24.791],[37.1963,24.7896],[37.1787,24.7994],[37.1658,24.8155],[37.1486,24.851],[37.2189,24.8466],[37.2442,24.8544],[37.2566,24.8712],[37.2581,24.9218],[37.28,24.9641],[37.277,24.9866],[37.2578,25.0286],[37.2515,25.0526],[37.2578,25.1115],[37.256,25.1341],[37.2422,25.1753],[37.2305,25.1937],[37.2117,25.2143],[37.18,25.2391],[37.1707,25.2578],[37.1423,25.2798],[37.1053,25.3222],[37.0933,25.3445],[37.0864,25.3854],[37.0646,25.4097],[37.0598,25.4196],[37.0774,25.4311],[37.0627,25.4537],[37.0182,25.4947],[37.0106,25.5074],[36.9945,25.55],[36.9704,25.5705],[36.97,25.5886],[36.9363,25.6461],[36.9235,25.6548],[36.8816,25.6728],[36.8423,25.7298],[36.8174,25.758],[36.7957,25.7595],[36.7937,25.7483],[36.804,25.7268],[36.7922,25.7206],[36.7796,25.7241],[36.7489,25.7439],[36.7249,25.7539],[36.7023,25.78],[36.6948,25.7956],[36.6939,25.8229],[36.6818,25.8256],[36.6756,25.8305],[36.6634,25.8557],[36.6621,25.8791],[36.6716,25.9014],[36.6926,25.9233],[36.7058,25.9438],[36.7095,25.9711],[36.7056,25.9993],[36.6961,26.0223],[36.6724,26.0452],[36.6406,26.0602],[36.6056,26.0683],[36.5725,26.0707],[36.5366,26.0824],[36.5127,26.111],[36.4492,26.2469],[36.4263,26.2818],[36.3828,26.3345],[36.3089,26.4982],[36.2298,26.6256],[36.1821,26.6802],[36.1242,26.7268],[36.0977,26.754],[36.0819,26.7973],[36.0518,26.8447],[36.032,26.9068],[36.0139,26.9023],[36.0003,26.9135],[35.9767,26.9477],[35.9119,26.9996],[35.8317,27.0927],[35.8031,27.1421],[35.7986,27.16],[35.8128,27.1911],[35.808,27.2031],[35.784,27.2355],[35.7,27.3248],[35.6404,27.3635],[35.6167,27.3896],[35.5899,27.4289],[35.5596,27.4556],[35.5215,27.5185],[35.5105,27.5442],[35.5068,27.5644],[35.5062,27.6005],[35.5003,27.6193],[35.492,27.6324],[35.459,27.6634],[35.4408,27.6903],[35.4151,27.7514],[35.3944,27.777],[35.3648,27.7897],[35.3513,27.8014],[35.3368,27.8337],[35.3324,27.8622],[35.3228,27.8763],[35.271,27.9278],[35.2552,27.9528],[35.2456,27.9623],[35.23,27.9687],[35.1815,28.0029],[35.1815,27.996],[35.1747,27.996],[35.1636,28.0093],[35.1765,28.0195],[35.2163,28.0377],[35.2269,28.0331],[35.2163,28.0544],[35.1747,28.065],[35.1678,28.065],[35.1678,28.0582],[35.1618,28.0582],[35.1448,28.0764],[35.1104,28.0789],[35.0986,28.0897],[35.0519,28.1196],[35.042,28.113],[35.0197,28.1135],[35.0308,28.0991],[34.9979,28.1142],[34.9758,28.1034],[34.9373,28.0913],[34.9277,28.0786],[34.9209,28.0786],[34.9209,28.0854],[34.9009,28.0823],[34.8602,28.0854],[34.8464,28.0712],[34.8389,28.0786],[34.8389,28.0854],[34.8464,28.0854],[34.8426,28.0998],[34.8477,28.1055],[34.8662,28.1128],[34.847,28.1176],[34.8368,28.1163],[34.8254,28.1128],[34.8254,28.1059],[34.8328,28.1059],[34.8328,28.0991],[34.8216,28.0958],[34.8143,28.0889],[34.8049,28.0712],[34.8018,28.0754],[34.7918,28.0786],[34.8016,28.0904],[34.8191,28.0991],[34.8191,28.1128],[34.7937,28.1111],[34.7865,28.1047],[34.7844,28.0929],[34.7774,28.0962],[34.7708,28.0929],[34.7708,28.1059],[34.765,28.1059],[34.765,28.0991],[34.757,28.0991],[34.7473,28.112],[34.7424,28.1116],[34.7366,28.1059],[34.7274,28.1121],[34.7092,28.1401],[34.695,28.1265],[34.682,28.1352],[34.6784,28.1308],[34.6746,28.1128],[34.6471,28.0991],[34.6471,28.0929],[34.6683,28.0786],[34.6683,28.0712],[34.6618,28.0708],[34.6553,28.065],[34.6471,28.0712],[34.6414,28.0417],[34.635,28.0333],[34.613,28.0302],[34.6148,28.035],[34.6205,28.0377],[34.613,28.0445],[34.6087,28.0588],[34.6062,28.096],[34.5989,28.1033],[34.5744,28.0941],[34.5789,28.1059],[34.5728,28.1128],[34.5874,28.1318],[34.6056,28.1426],[34.6062,28.1475],[34.6267,28.1605],[34.6205,28.1674],[34.6271,28.1767],[34.6403,28.1811],[34.6403,28.1764],[34.6335,28.1749],[34.6517,28.1678],[34.6577,28.1706],[34.6609,28.1811],[34.6553,28.1811],[34.6553,28.1879],[34.6481,28.1942],[34.6496,28.2009],[34.6683,28.209],[34.6649,28.2245],[34.6746,28.2705],[34.6887,28.2636],[34.6887,28.2773],[34.6804,28.2717],[34.6746,28.2772],[34.6947,28.2944],[34.715,28.3275],[34.7305,28.3636],[34.7411,28.4106],[34.7606,28.4366],[34.7751,28.4833],[34.8038,28.5271],[34.7962,28.5722],[34.7934,28.6194],[34.7785,28.6645],[34.7969,28.7258],[34.8098,28.758],[34.8254,28.7844],[34.8254,28.7906],[34.8191,28.7906],[34.8361,28.8165],[34.8386,28.8286],[34.8328,28.8459],[34.8441,28.8764],[34.842,28.8896],[34.8254,28.8942],[34.8254,28.9004],[34.8401,28.9224],[34.8563,28.9638],[34.8638,29.0063],[34.8526,29.0314],[34.8526,29.0451],[34.8735,29.0853],[34.8936,29.1747],[34.9094,29.2101],[34.9094,29.2307],[34.919,29.2391],[34.9421,29.2505],[34.9352,29.2673],[34.9326,29.2893],[34.9364,29.3039],[34.9481,29.2983],[34.9507,29.3057],[34.9556,29.3051],[34.948,29.32],[34.9453,29.3369],[34.9494,29.3517],[36.0164,29.19],[36.0438,29.1909],[36.0695,29.2],[36.4771,29.4946],[36.7049,29.8312],[36.7287,29.8535],[36.7562,29.8655],[37.4702,29.9946],[37.4917,30.0112],[37.6345,30.3128],[37.6476,30.3309],[37.6707,30.3476],[37.9814,30.4988],[37.48,31.0073],[36.9595,31.491],[37.9505,31.7445],[38.9634,31.9943],[38.9981,32.0069],[39.1168,32.1029],[39.1362,32.1154],[39.1577,32.1213],[40.029,31.9945],[40.3703,31.9385],[40.4241,31.9205],[40.4798,31.8928],[42.0754,31.0799],[42.8587,30.4947],[44.6918,29.2018],[44.7175,29.1931],[46.3575,29.0631],[46.5324,29.0957],[47.4335,28.9947],[47.4945,28.904],[47.5499,28.7706],[47.5584,28.6915],[47.568,28.661],[47.5817,28.6315],[47.5968,28.6088],[47.6411,28.5772],[47.6598,28.56],[47.6681,28.5335],[48.4328,28.5405],[48.4564,28.5185],[48.4946,28.5001],[48.5077,28.4492],[48.5078,28.4157],[48.499,28.3934],[48.4761,28.4008],[48.4688,28.3871],[48.4883,28.3859],[48.5049,28.3896],[48.5173,28.399],[48.5239,28.4145],[48.5355,28.4076],[48.5349,28.3987],[48.5239,28.3803],[48.5178,28.3542],[48.5171,28.3424],[48.5222,28.3188],[48.5349,28.2988],[48.6184,28.2173],[48.6235,28.2053],[48.6091,28.1861],[48.6017,28.1674],[48.6008,28.1478],[48.6065,28.1265],[48.6548,28.0616],[48.6521,28.0461],[48.702,28.024],[48.7471,28.024],[48.792,28.007],[48.7845,27.9892],[48.7781,27.9866],[48.764,27.9892],[48.7468,27.9816],[48.7424,27.9752],[48.7437,27.9613],[48.7533,27.948],[48.7733,27.9298],[48.7962,27.9136],[48.8147,27.9067],[48.8152,27.9022],[48.8377,27.8723],[48.8779,27.8368],[48.8827,27.8267],[48.8738,27.8066],[48.8734,27.7821],[48.8767,27.777],[48.8745,27.7699],[48.8528,27.7375],[48.8392,27.7286],[48.8477,27.7487],[48.8455,27.7733],[48.8485,27.7873],[48.8576,27.8035],[48.8529,27.8179],[48.8381,27.804],[48.8218,27.7668],[48.805,27.7565],[48.8234,27.7996],[48.8255,27.8111],[48.8206,27.83],[48.8125,27.8286],[48.804,27.815],[48.7852,27.7447],[48.7845,27.7286],[48.7788,27.7196],[48.78,27.7141],[48.7914,27.7149],[48.7969,27.7197],[48.804,27.7365],[48.8113,27.7428],[48.8113,27.6982],[48.8153,27.6876],[48.8246,27.689],[48.834,27.6975],[48.8392,27.7081],[48.8462,27.6971],[48.8455,27.6671],[48.8581,27.6628],[48.8677,27.6678],[48.8801,27.6876],[48.8805,27.6703],[48.8733,27.6597],[48.8782,27.6506],[48.8771,27.6445],[48.8596,27.6404],[48.8733,27.6125],[48.849,27.6234],[48.8389,27.6232],[48.8318,27.6125],[48.8528,27.6046],[48.8708,27.6056],[48.8848,27.6151],[48.8938,27.633],[48.9006,27.633],[48.9075,27.6187],[48.8953,27.6077],[48.8911,27.5881],[48.8967,27.572],[48.9143,27.5715],[48.9216,27.5788],[48.9095,27.5927],[48.9075,27.5994],[48.9153,27.6086],[48.926,27.6138],[48.9685,27.6203],[48.9817,27.6146],[49.0173,27.5852],[49.0542,27.5683],[49.064,27.5563],[49.0447,27.5442],[49.0589,27.5382],[49.0716,27.5395],[49.0776,27.5465],[49.072,27.5578],[49.1063,27.5469],[49.1443,27.5442],[49.1785,27.5578],[49.2398,27.5451],[49.2551,27.5324],[49.2781,27.5032],[49.2991,27.4899],[49.3053,27.4821],[49.3128,27.4486],[49.3001,27.4481],[49.2927,27.4529],[49.2899,27.4623],[49.2918,27.4753],[49.2849,27.4753],[49.2639,27.4529],[49.2088,27.4581],[49.1892,27.4411],[49.1819,27.4411],[49.1751,27.4583],[49.1577,27.4585],[49.1198,27.4411],[49.1614,27.4269],[49.1831,27.4111],[49.1955,27.4064],[49.207,27.3952],[49.2295,27.4118],[49.2402,27.4272],[49.2638,27.4139],[49.2568,27.4001],[49.2375,27.3881],[49.2297,27.3797],[49.2234,27.3313],[49.2458,27.3394],[49.2674,27.3552],[49.2788,27.3588],[49.3128,27.345],[49.3049,27.3255],[49.319,27.2664],[49.3171,27.2237],[49.3226,27.2057],[49.3395,27.2078],[49.3384,27.1896],[49.3452,27.1828],[49.356,27.185],[49.3669,27.1942],[49.3618,27.2091],[49.3709,27.2187],[49.3864,27.2196],[49.4009,27.2078],[49.4071,27.2153],[49.4124,27.204],[49.3975,27.1626],[49.3888,27.1593],[49.3669,27.1606],[49.3748,27.1491],[49.3991,27.1447],[49.4071,27.1327],[49.4172,27.1381],[49.4351,27.1668],[49.4359,27.1623],[49.4419,27.1606],[49.4319,27.1428],[49.4402,27.1398],[49.4657,27.147],[49.4813,27.1444],[49.5083,27.134],[49.5244,27.1327],[49.4973,27.1591],[49.4891,27.1747],[49.5041,27.1879],[49.5164,27.1884],[49.5349,27.1762],[49.5449,27.1737],[49.5527,27.1767],[49.5721,27.1942],[49.5594,27.154],[49.5586,27.1396],[49.5701,27.1041],[49.5755,27.0986],[49.5942,27.0907],[49.6125,27.072],[49.6702,26.9909],[49.6995,26.9582],[49.7367,26.9409],[49.7708,26.9136],[49.833,26.888],[49.8718,26.8625],[49.9421,26.8583],[49.973,26.8424],[50.002,26.817],[50.052,26.7559],[50.0691,26.7286],[50.1419,26.6813],[50.1585,26.6649],[50.1619,26.6392],[50.1167,26.6754],[50.0925,26.6891],[50.0379,26.6952],[50.0237,26.6995],[50.014,26.7108],[50.0064,26.7476],[49.9976,26.7414],[49.9885,26.7244],[49.9837,26.7082],[49.9832,26.6837],[49.9865,26.6728],[50.0064,26.6486],[50.0022,26.5874],[50.0037,26.5707],[50.0306,26.4946],[50.0418,26.4785],[50.0583,26.4639],[50.0765,26.4538],[50.1623,26.4271],[50.1916,26.4036],[50.2092,26.3695],[50.2166,26.3239],[50.216,26.2151],[50.2122,26.1913],[50.202,26.1714],[50.1824,26.1601],[50.1819,26.1755],[50.1741,26.1807],[50.1634,26.1772],[50.1546,26.1662],[50.161,26.1411],[50.1584,26.1025],[50.1414,26.036],[50.1258,26.0465],[50.1214,26.0607],[50.1203,26.0912],[50.1133,26.1033],[50.0868,26.1253],[50.0736,26.1315],[50.0716,26.1592],[50.0657,26.1737],[50.0457,26.1945],[50.0324,26.2011],[50.021,26.1977],[49.9949,26.1522],[49.9758,26.1396],[49.981,26.1261],[49.9973,26.1082],[50.0088,26.0865],[50.0104,26.0769],[49.9932,26.0681],[49.99,26.0605],[49.9969,26.0173],[49.99,26.0018],[50.0068,25.9965],[50.021,26.0045],[50.0282,26.0195],[50.0241,26.036],[50.0337,26.0334],[50.052,26.0154],[50.0646,26.0134],[50.0669,25.9963],[50.1013,25.9895],[50.1115,25.976],[50.1167,25.9582],[50.1277,25.9404],[50.1277,25.9335],[50.1078,25.9147],[50.1183,25.8679],[50.1419,25.8161],[50.1619,25.7827],[50.222,25.7174],[50.2472,25.6794],[50.2575,25.6319],[50.2512,25.6319],[50.2337,25.6795],[50.2267,25.6872],[50.2146,25.6896],[50.1875,25.7036],[50.175,25.7204],[50.1592,25.7318],[50.1447,25.7333],[50.1414,25.7138],[50.1487,25.6999],[50.1743,25.683],[50.1824,25.6728],[50.1892,25.6872],[50.1961,25.6872],[50.2341,25.6152],[50.348,25.4821],[50.3743,25.4612],[50.362,25.503],[50.3814,25.5129],[50.3859,25.5106],[50.39,25.4887],[50.4021,25.478],[50.4102,25.4641],[50.4629,25.4469],[50.4715,25.4372],[50.4909,25.3923],[50.4834,25.3854],[50.4956,25.3701],[50.5204,25.3148],[50.5251,25.2927],[50.5176,25.2449],[50.5198,25.2321],[50.5491,25.1748],[50.5516,25.1595],[50.5454,25.1186],[50.5535,25.0779],[50.5622,25.0548],[50.5728,25.0429],[50.5804,25.0622],[50.6063,25.0427],[50.6448,24.9951],[50.6616,24.98],[50.6814,24.9139],[50.7066,24.8989],[50.7264,24.8817],[50.735,24.8434],[50.7373,24.7822],[50.7606,24.7364],[50.7713,24.727],[50.7861,24.7272],[50.8079,24.7466]]}];
        const project = ([lon, lat]) => ({ x: 450 + (lon - 55.35) * 290, y: 280 - (lat - 25.1) * 320 });
        const EMIRATE_PINS = [
            { name: 'رأس الخيمة', coord: [55.9762,25.7895], dx: 15, dy: -20 },
            { name: 'الفجيرة', coord: [56.3265,25.1288], dx: -45, dy: 32 },
            { name: 'أم القيوين', coord: [55.5552,25.5647], dx: -55, dy: -20 },
            { name: 'عجمان', coord: [55.435,25.4052], dx: 65, dy: -18 },
            { name: 'الشارقة', coord: [55.3958,25.3463], dx: -65, dy: -8 },
            { name: 'دبي', coord: [55.2708,25.2048], dx: -55, dy: 18 },
            { name: 'بوظبي', coord: [54.3773,24.4539], dx: 45, dy: -22 }
        ];

        // Split each road leg into game stops, retaining the road shape between stops.
        function splitRoad(points, count) {
            const projected = points.map(project);
            const lengths = [0];
            for (let i = 1; i < projected.length; i++) {
                lengths.push(lengths[i - 1] + Math.hypot(projected[i].x - projected[i-1].x, projected[i].y - projected[i-1].y));
            }
            const total = lengths[lengths.length - 1];
            const at = distance => {
                let i = 1;
                while (i < lengths.length - 1 && lengths[i] < distance) i++;
                const span = lengths[i] - lengths[i-1];
                const t = span ? (distance - lengths[i-1]) / span : 0;
                return { x: projected[i-1].x + t * (projected[i].x - projected[i-1].x), y: projected[i-1].y + t * (projected[i].y - projected[i-1].y) };
            };
            return Array.from({length: count}, (_, i) => {
                const from = total * i / count, to = total * (i+1) / count;
                return [at(from), ...projected.filter((_, j) => lengths[j] > from && lengths[j] < to), at(to)];
            });
        }
        const sharedCounts = [4, 4, 2, 2, 2];
        const destinations = ['الفجيرة', 'أم القيوين', 'عجمان', 'الشارقة', 'دبي'];
        const SHARED_SEGMENTS = ROAD_GEOMETRY.shared.flatMap((leg, i) => splitRoad(leg, sharedCounts[i]).map((path, j) => ({
            path, emirate: j === sharedCounts[i]-1 ? destinations[i] : `في الطريق إلى ${destinations[i]}`
        })));
        const SHARED_LAST_STEP = SHARED_SEGMENTS.length;
        function makeRoute(key, finalCount) {
            // Concatenate route legs at the via points before dividing the final section.
            const lastRoad = ROAD_GEOMETRY[key].flatMap((leg, i) => i ? leg.slice(1) : leg);
            const segments = [...SHARED_SEGMENTS, ...splitRoad(lastRoad, finalCount).map(path => ({path, emirate: 'في الطريق إلى بوظبي'}))];
            const first = segments[0].path[0];
            const nodes = [{...first, step: 0, emirate: 'رأس الخيمة (البداية)', type: 'start'}];
            segments.forEach((segment, i) => {
                const step = i + 1, isFinish = step === segments.length;
                let type = 'normal';
                // These are game events, not claims about real camera or toll locations.
                if (!isFinish) {
                    if (key === 'e11' && step > SHARED_LAST_STEP && step % 3 === 0) type = 'salik';
                    else if (key === 'e311' && step === 18) type = 'salik';
                    else if (step % (key === 'e611' ? 7 : 4) === 0) type = 'radar';
                    else if (step % 5 === 0) type = 'hazard';
                }
                nodes.push({...segment.path[segment.path.length - 1], step, path: segment.path,
                    emirate: isFinish ? 'بوظبي (خط النهاية)' : segment.emirate,
                    type: isFinish ? 'finish' : type});
            });
            return nodes;
        }
        const HIGHWAY_ROUTES = { e11: makeRoute('e11', 7), e311: makeRoute('e311', 12), e611: makeRoute('e611', 17) };

        const HIGHWAY_META = {
            e11: {
                id: 'e11',
                name: 'شارع الشيخ زايد (E11)',
                shortName: '🔴 الشيخ زايد E11',
                salikChance: 0.60,
                radarChance: 0.80,
                hazardChance: 0.50,
                badgeClass: 'bg-rose-100 text-rose-800 border border-rose-300'
            },
            e311: {
                id: 'e311',
                name: 'شارع محمد بن زايد (E311)',
                shortName: '🟡 محمد بن زايد E311',
                salikChance: 0.25,
                radarChance: 0.45,
                hazardChance: 0.30,
                badgeClass: 'bg-amber-100 text-amber-800 border border-amber-300'
            },
            e611: {
                id: 'e611',
                name: 'شارع الإمارات (E611)',
                shortName: '🟢 شارع الإمارات E611',
                salikChance: 0.0,
                radarChance: 0.14,
                hazardChance: 0.12,
                badgeClass: 'bg-emerald-100 text-emerald-800 border border-emerald-300'
            }
        };

        const DIFFICULTY_META = {
            easy:   { label: 'سؤال سهل • خطوة واحدة',  steps: 1, cost: 0,   reward: 100 },
            medium: { label: 'سؤال متوسط • خطوتين',    steps: 2, cost: 100, reward: 200 },
            hard:   { label: 'سؤال صعب • 3 خطوات',     steps: 3, cost: 200, reward: 350 }
        };

        /* ==========================================================================
           4. EMIRATI TRIVIA QUESTION BANK (EASY, MEDIUM, HARD)
           ========================================================================== */
        const QUESTION_BANK = {
            easy: [
                { cat: 'جغرافيا الإمارات', q: 'شو هي عاصمة دولة الإمارات العربية المتحدة؟', options: ['بوظبي', 'دبي', 'الشارقة', 'العين'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو يسمون القهوة العربية اللي تنصب للضيوف في الميلس؟', options: ['فنيال قهوة', 'كرك', 'شاي حليب', 'سحلب'], ans: 0 },
                { cat: 'معالم الإمارات', q: 'وين يقع أطول برج في العالم (برج خليفة)؟', options: ['دبي', 'بوظبي', 'رأس الخيمة', 'عجمان'], ans: 0 },
                { cat: 'الرمسة الإماراتية', q: 'يوم يقولون لك في الإمارات "مرحبا الساع"، شو معناتها؟', options: ['أهلاً وسهلاً في كل وقت', 'مع السلامة', 'كم الساعة الحين', 'تصبح على خير'], ans: 0 },
                { cat: 'تاريخ الإمارات', q: 'في أي سنة تم إعلان اتحاد دولة الإمارات العربية المتحدة؟', options: ['1971', '1968', '1975', '1980'], ans: 0 },
                { cat: 'جغرافيا الإمارات', q: 'كم عدد الإمارات اللي تتكون منها دولة الإمارات؟', options: ['7 إمارات', '5 إمارات', '6 إمارات', '8 إمارات'], ans: 0 },
                { cat: 'عالم السيارات', q: 'شو يعني مصطلح "بنّجر التاير" عند أهل الإمارات؟', options: ['انثقب الإطار ونسم هواه', 'خلص البترول', 'سخنت المكينة', 'انكسر الجام'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو اسم الأكلة الشعبية الإماراتية المكونة من خبز الرقاق والمرق واللحم؟', options: ['الثريد', 'الهريس', 'البلاليط', 'اللقيمات'], ans: 0 },
                { cat: 'معالم الإمارات', q: 'أي إمارة تلقب بـ "دار الزين"؟', options: ['مدينة العين', 'الفجيرة', 'أم القيوين', 'رأس الخيمة'], ans: 0 },
                { cat: 'رموز وطنية', q: 'كم لون في علم دولة الإمارات العربية المتحدة؟', options: ['4 ألوان', '3 ألوان', '5 ألوان', 'لونين'], ans: 0 }
            ],
            medium: [
                { cat: 'جغرافيا الإمارات', q: 'شو اسم أعلى قمة جبلية في دولة الإمارات وتقع في رأس الخيمة؟', options: ['جبل جيس', 'جبل حفيت', 'جبل مبرح', 'جبل علي'], ans: 0 },
                { cat: 'معالم الإمارات', q: 'في أي إمارة يقع "متحف اللوفر"؟', options: ['بوظبي', 'دبي', 'الشارقة', 'رأس الخيمة'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو اسم السفينة الخشبية التقليدية اللي كانوا يستخدمونها أهل الإمارات في الغوص على اللؤلؤ؟', options: ['البوم / الجلبوت', 'اليخت', 'العبرة', 'الطراد'], ans: 0 },
                { cat: 'جغرافيا الإمارات', q: 'أي إمارة هي الوحيدة اللي تطل بالكامل على خليج عُمان وما تطل على الخليج العربي؟', options: ['الفجيرة', 'رأس الخيمة', 'أم القيوين', 'عجمان'], ans: 0 },
                { cat: 'ثقافة عامة', q: 'من هو شاعر المليون والأديب الإماراتي صاحب قصائد النبط المشهورة "فتى العرب"؟', options: ['الماجدي بن ظاهر', 'المتنبي', 'أحمد شوقي', 'نزار قباني'], ans: 0 },
                { cat: 'تاريخ الإمارات', q: 'في أي تاريخ تحتفل دولة الإمارات بعيد الاتحاد كل سنة؟', options: ['2 ديسمبر', '1 يناير', '18 نوفمبر', '14 فبراير'], ans: 0 },
                { cat: 'معالم الإمارات', q: 'وين تقع محمية "الوثبة" للأراضي الرطبة اللي تعيش فيها طيور الفلامنجو؟', options: ['بوظبي', 'عجمان', 'الفجيرة', 'أم القيوين'], ans: 0 },
                { cat: 'عالم السيارات', q: 'شو رمز الشارع السريع الرئيسي اللي يربط بوظبي بدبي والشارقة وصولاً لرأس الخيمة؟', options: ['E11', 'E44', 'E99', 'E22'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو يسمون الشخص اللي يقود سفينة الغوص في رحلة البحث عن اللؤلؤ؟', options: ['النوخذة', 'الغيص', 'السيب', 'الطواش'], ans: 0 },
                { cat: 'جغرافيا الإمارات', q: 'شو اسم الواحة المشهورة في مدينة العين وتضم آلاف أشجار النخيل ونظام الأفلاج؟', options: ['واحة العين', 'واحة ليوا', 'واحة الذيد', 'واحة مسافي'], ans: 0 }
            ],
            hard: [
                { cat: 'تاريخ الإمارات', q: 'وين تم توقيع وثيقة قيام اتحاد دولة الإمارات العربية المتحدة سنة 1971؟', options: ['دار الاتحاد (قصر الضيافة بدبي)', 'قصر الحصن ببوظبي', 'حصن الفهيدي', 'قصر المويجعي'], ans: 0 },
                { cat: 'إنجازات الإمارات', q: 'شو اسم أول رائد فضاء إماراتي وصل لمحطة الفضاء الدولية؟', options: ['هزاع المنصوري', 'سلطان النيادي', 'نورا المطروشي', 'محمد الملا'], ans: 0 },
                { cat: 'جغرافيا الإمارات', q: 'كم يبلغ ارتفاع قمة جبل جيس في رأس الخيمة تقريباً؟', options: ['1,934 متر', '1,240 متر', '2,500 متر', '980 متر'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو اسم الشخص اللي كان يشتري ويبيع اللؤلؤ في الخليج قديماً؟', options: ['الطواش', 'المجدمي', 'الرضيف', 'النهام'], ans: 0 },
                { cat: 'معالم تاريخية', q: 'شو اسم أقدم مبنى حجري تاريخي في قلب العاصمة بوظبي؟', options: ['قصر الحصن', 'قلعة الجاهلي', 'حصن ضاية', 'قلعة الفجيرة'], ans: 0 },
                { cat: 'تراث الإمارات', q: 'شو اسم المغني اللي يرفع معنويات البحارة على ظهر السفينة بالأهازيج البحرية؟', options: ['النهام', 'النوخذة', 'السكوني', 'الغيص'], ans: 0 },
                { cat: 'إنجازات الإمارات', q: 'شو اسم المسبار الإماراتي اللي وصل بنجاح لمدار كوكب المريخ سنة 2021؟', options: ['مسبار الأمل', 'مسبار زايد', 'مسبار المستقبل', 'مسبار خليفة'], ans: 0 },
                { cat: 'جغرافيا الإمارات', q: 'شو اسم الصحراء الرملية الضخمة اللي تقع فيها واحات ليوا في المنطقة الغربية؟', options: ['الربع الخالي', 'صحراء الدهناء', 'صحراء النفود', 'بادية الشام'], ans: 0 }
            ]
        };

        /* ==========================================================================
           5. GAME STATE & INITIALIZATION
           ========================================================================== */
        const DEFAULT_TEAM_NAMES = ['فريق العاصفة', 'فريق الذيد', 'فريق الهير', 'فريق ليوا'];

        let gameState = {
            teamCount: 2,
            setupTeams: [],
            teams: [],
            currentTurnIndex: 0,
            round: 1,
            isAnimating: false,
            usedQuestions: { easy: [], medium: [], hard: [] },
            timerInterval: null
        };

        function initLobby() {
            gameState.setupTeams = [
                { name: DEFAULT_TEAM_NAMES[0], vehicleId: 'vtc',     colorHex: CAR_COLORS[0].hex },
                { name: DEFAULT_TEAM_NAMES[1], vehicleId: 'station', colorHex: CAR_COLORS[1].hex },
                { name: DEFAULT_TEAM_NAMES[2], vehicleId: 'safari',  colorHex: CAR_COLORS[2].hex },
                { name: DEFAULT_TEAM_NAMES[3], vehicleId: 'gmc',     colorHex: CAR_COLORS[3].hex }
            ];
            setTeamCount(2);
        }

        function setTeamCount(count) {
            gameState.teamCount = count;
            document.querySelectorAll('.team-count-btn').forEach(btn => {
                const c = Number(btn.dataset.count);
                if (c === count) {
                    btn.className = 'team-count-btn px-4 py-2.5 rounded-xl font-black text-sm border-2 border-amber-500 bg-amber-500 text-stone-950 shadow cursor-pointer';
                } else {
                    btn.className = 'team-count-btn px-4 py-2.5 rounded-xl font-black text-sm border-2 border-stone-200 bg-stone-50 text-stone-700 hover:border-amber-300 cursor-pointer';
                }
            });
            renderSetupCards();
        }

        function renderSetupCards() {
            const grid = document.getElementById('teamsSetupGrid');
            let html = '';

            for (let i = 0; i < gameState.teamCount; i++) {
                const st = gameState.setupTeams[i];
                const selectedVeh = VEHICLES.find(v => v.id === st.vehicleId) || VEHICLES[0];

                html += `
                    <div class="bg-white rounded-3xl p-4 sm:p-5 shadow-md border-2 border-stone-200 hover:border-amber-400 transition">
                        <div class="flex items-center justify-between gap-2 mb-3">
                            <span class="px-3 py-1 rounded-full bg-stone-900 text-amber-400 text-xs font-black">الفريق ${i + 1}</span>
                            <span class="text-xs font-extrabold text-emerald-700 bg-emerald-50 px-2.5 py-0.5 rounded-lg border border-emerald-200">رصيد البداية: 300 د.إ</span>
                        </div>

                        <!-- Team Name Input -->
                        <div class="mb-3">
                            <label class="block text-xs font-extrabold text-stone-600 mb-1">اسم الفريق:</label>
                            <input type="text" value="${st.name}" oninput="updateSetupName(${i}, this.value)" placeholder="اكتب اسم الفريق..."
                                class="w-full px-3.5 py-2 rounded-xl border-2 border-stone-200 focus:border-amber-500 focus:outline-none font-bold text-sm text-stone-900 bg-stone-50"/>
                        </div>

                        <!-- Vehicle Selector -->
                        <div class="mb-3">
                            <label class="block text-xs font-extrabold text-stone-600 mb-1.5">اختر الموتر:</label>
                            <div class="grid grid-cols-2 gap-2">
                                ${VEHICLES.map(v => {
                                    const active = v.id === st.vehicleId;
                                    return `
                                        <button type="button" onclick="updateSetupVehicle(${i}, '${v.id}')"
                                            class="p-2 rounded-xl border-2 text-right transition flex items-center gap-2 cursor-pointer ${active ? 'border-amber-500 bg-amber-50 shadow-sm' : 'border-stone-200 bg-white hover:border-stone-300'}">
                                            <div class="w-12 h-7 shrink-0">${v.topDownSvg(st.colorHex)}</div>
                                            <div class="min-w-0">
                                                <div class="text-[11px] font-black text-stone-900 truncate">${v.name}</div>
                                                <div class="text-[9px] font-bold text-stone-500 truncate">${v.badge}</div>
                                            </div>
                                        </button>
                                    `;
                                }).join('')}
                            </div>
                        </div>

                        <!-- Color Selector & Live Preview -->
                        <div class="flex items-center justify-between gap-3 pt-2 border-t border-stone-100">
                            <div>
                                <span class="block text-[11px] font-extrabold text-stone-500 mb-1">لون الموتر:</span>
                                <div class="flex items-center gap-1.5">
                                    ${CAR_COLORS.map(col => {
                                        const isCol = col.hex === st.colorHex;
                                        return `
                                            <button type="button" title="${col.name}" onclick="updateSetupColor(${i}, '${col.hex}')"
                                                class="w-6 h-6 rounded-full border-2 transition transform cursor-pointer ${isCol ? 'scale-125 border-amber-500 ring-2 ring-amber-300' : 'border-stone-300 hover:scale-110'}"
                                                style="background-color: ${col.hex}"></button>
                                        `;
                                    }).join('')}
                                </div>
                            </div>
                            <div class="w-24 h-12 bg-stone-100 rounded-xl p-1 border border-stone-200 flex items-center justify-center">
                                ${selectedVeh.topDownSvg(st.colorHex)}
                            </div>
                        </div>
                    </div>
                `;
            }

            grid.innerHTML = html;
        }

        function updateSetupName(idx, val) {
            gameState.setupTeams[idx].name = val.trim() || DEFAULT_TEAM_NAMES[idx];
        }

        function updateSetupVehicle(idx, vehId) {
            gameState.setupTeams[idx].vehicleId = vehId;
            renderSetupCards();
        }

        function updateSetupColor(idx, hex) {
            gameState.setupTeams[idx].colorHex = hex;
            renderSetupCards();
        }

        /* ==========================================================================
           6. START GAME & BUILD SVG MAP
           ========================================================================== */
        function startGame() {
            playSound('start');

            gameState.teams = [];
            for (let i = 0; i < gameState.teamCount; i++) {
                const st = gameState.setupTeams[i];
                const veh = VEHICLES.find(v => v.id === st.vehicleId) || VEHICLES[0];
                gameState.teams.push({
                    id: `team_${i}`,
                    name: st.name || DEFAULT_TEAM_NAMES[i],
                    vehicle: veh,
                    color: st.colorHex,
                    money: 300,
                    highway: 'e311', // Start on balanced Sheikh Mohammed Bin Zayed Road
                    step: 0,
                    skipNextTurn: false,
                    skipReason: '',
                    stats: { correctAnswers: 0, radarFines: 0, salikPaid: 0 }
                });
            }

            gameState.currentTurnIndex = 0;
            gameState.round = 1;
            gameState.isAnimating = false;
            gameState.usedQuestions = { easy: [], medium: [], hard: [] };

            document.getElementById('setupScreen').classList.add('hidden');
            document.getElementById('gameScreen').classList.remove('hidden');
            document.getElementById('restartBtnHeader').classList.remove('hidden');

            buildMapSVG();
            updateUI();
            setTicker(`🚦 انطلقت الرحلة من رأس الخيمة! الدور على "${gameState.teams[0].name}".`);
        }

        function getTeamRoute(team) {
            return HIGHWAY_ROUTES[team.highway || 'e311'] || HIGHWAY_ROUTES.e311;
        }

        function getTeamProgressPct(team) {
            const route = getTeamRoute(team);
            return Math.min(1, Math.max(0, team.step / (route.length - 1)));
        }

        function buildMapSVG() {
            const buildLineD = nodes => nodes.slice(1).flatMap(n => n.path).map((p, i) => `${i ? 'L' : 'M'} ${p.x.toFixed(1)},${p.y.toFixed(1)}`).join(' ');
            document.getElementById('geographyLayer').innerHTML = COUNTRY_OUTLINES.map(country => `<path d="${country.points.map((p, i) => { const q = project(p); return `${i ? 'L' : 'M'} ${q.x.toFixed(1)},${q.y.toFixed(1)}`; }).join(' ')} Z" fill="${country.uae ? '#f4dfae' : '#e7ddc5'}" stroke="#b9a882" stroke-width="1"/>`).join('');

            const dE11 = buildLineD(HIGHWAY_ROUTES.e11);
            const dE311 = buildLineD(HIGHWAY_ROUTES.e311);
            const dE611 = buildLineD(HIGHWAY_ROUTES.e611);

            document.getElementById('highwayE11Border').setAttribute('d', dE11);
            document.getElementById('highwayE11Path').setAttribute('d', dE11);
            document.getElementById('highwayE11Dash').setAttribute('d', dE11);

            document.getElementById('highwayE311Border').setAttribute('d', dE311);
            document.getElementById('highwayE311Path').setAttribute('d', dE311);
            document.getElementById('highwayE311Dash').setAttribute('d', dE311);

            document.getElementById('highwayE611Border').setAttribute('d', dE611);
            document.getElementById('highwayE611Path').setAttribute('d', dE611);
            document.getElementById('highwayE611Dash').setAttribute('d', dE611);

            // Leaders keep crowded city labels separate from their actual coordinates.
            document.getElementById('emirateLabelsLayer').innerHTML = EMIRATE_PINS.map(em => {
                const p = project(em.coord);
                return `<g><circle cx="${p.x}" cy="${p.y}" r="3.5" fill="#111827" stroke="white" stroke-width="1"/>
                    <path d="M ${p.x} ${p.y} l ${em.dx} ${em.dy}" stroke="#334155" stroke-width="1"/>
                    <text x="${p.x + em.dx}" y="${p.y + em.dy}" text-anchor="middle" fill="#111827" stroke="#fff8e6" stroke-width="4" paint-order="stroke" font-size="13" font-weight="900">${em.name}</text></g>`;
            }).join('');

            // Render Nodes for all 3 Highways
            const nodesLayer = document.getElementById('nodesLayer');
            let nodesHtml = '';

            const renderRouteNodes = (nodes, strokeCol) => {
                nodes.forEach(node => {
                    if (node.type === 'start' || node.type === 'finish') return;
                    if (node.type === 'salik') {
                        nodesHtml += `<g transform="translate(${node.x}, ${node.y})"><circle r="5" fill="#2563eb" stroke="#ffffff" stroke-width="1.5"/><text y="3" text-anchor="middle" font-size="6">🚧</text></g>`;
                    } else if (node.type === 'radar') {
                        nodesHtml += `<g transform="translate(${node.x}, ${node.y})"><circle r="5" fill="#e11d48" stroke="#ffffff" stroke-width="1.5"/><text y="3" text-anchor="middle" font-size="6">📸</text></g>`;
                    } else if (node.type === 'hazard') {
                        nodesHtml += `<g transform="translate(${node.x}, ${node.y})"><circle r="5" fill="#d97706" stroke="#ffffff" stroke-width="1.5"/><text y="3" text-anchor="middle" font-size="6">⚠️</text></g>`;
                    } else if (node.exitId) {
                        nodesHtml += `<g transform="translate(${node.x}, ${node.y})"><circle r="9" fill="#0284c7" stroke="#ffffff" stroke-width="1.6"/><text y="2.5" text-anchor="middle" fill="#ffffff" font-size="7" font-weight="900">⇄</text></g>`;
                    } else {
                        nodesHtml += `<g transform="translate(${node.x}, ${node.y})"><circle r="3" fill="#f8fafc" stroke="${strokeCol}" stroke-width="1.5"/></g>`;
                    }
                });
            };

            renderRouteNodes(HIGHWAY_ROUTES.e611, '#15803d');
            renderRouteNodes(HIGHWAY_ROUTES.e311, '#b45309');
            renderRouteNodes(HIGHWAY_ROUTES.e11,  '#dc2626');

            // Start & Finish Badges
            const startN = HIGHWAY_ROUTES.e11[0];
            const finishN = HIGHWAY_ROUTES.e11[HIGHWAY_ROUTES.e11.length - 1];
            nodesHtml += `
                <g transform="translate(${startN.x}, ${startN.y})">
                    <circle r="7" fill="#059669" stroke="#ffffff" stroke-width="2.8"/>
                    <text y="4.5" text-anchor="middle" font-size="8">🚦</text>
                </g>
                <g transform="translate(${finishN.x}, ${finishN.y})">
                    <circle r="8" fill="#dc2626" stroke="#fef08a" stroke-width="3.2"/>
                    <text y="5.5" text-anchor="middle" font-size="9">🏁</text>
                </g>
            `;
            nodesLayer.innerHTML = nodesHtml;

            // Create Team Car Tokens
            const carsLayer = document.getElementById('carsLayer');
            carsLayer.innerHTML = gameState.teams.map(team => `
                <g id="carToken_${team.id}" class="car-token" transform="translate(${startN.x}, ${startN.y})">
                    <g id="carInner_${team.id}">
                        <!-- Team Name Pill Above Car -->
                        <rect x="-25" y="-23" width="50" height="12" rx="6" fill="#1c1917" stroke="${team.color}" stroke-width="1.5"/>
                        <text x="0" y="-14" text-anchor="middle" fill="#ffffff" font-size="7" font-weight="800">${team.name.slice(0, 10)}</text>
                        <!-- Rotatable Top-Down Vehicle -->
                        <g id="carRotate_${team.id}" class="car-rotate" transform="rotate(140)">
                            <g transform="translate(-15, -8)">
                                <svg width="30" height="16" viewBox="0 0 120 64">
                                    ${team.vehicle.topDownSvg(team.color)}
                                </svg>
                            </g>
                        </g>
                    </g>
                </g>
            `).join('');

            updateCarPositions();
        }

        function updateCarPositions() {
            const activeTeamId = gameState.teams[gameState.currentTurnIndex]?.id;

            gameState.teams.forEach(team => {
                const route = getTeamRoute(team);
                const idx = Math.min(team.step, route.length - 1);
                const curr = route[idx];
                const next = route[Math.min(idx + 1, route.length - 1)];
                const prev = route[Math.max(idx - 1, 0)];

                // Calculate road tangent angle in degrees for top-down SVG (default faces 0 deg / +X)
                const dx = (idx < route.length - 1) ? (next.x - curr.x) : (curr.x - prev.x);
                const dy = (idx < route.length - 1) ? (next.y - curr.y) : (curr.y - prev.y);
                const angleDeg = Math.atan2(dy, dx) * (180 / Math.PI);

                // Offset cars on exact same highway & step
                const sameSpot = gameState.teams.filter(t => (t.highway || 'e311') === (team.highway || 'e311') && t.step === team.step);
                const subIdx = sameSpot.findIndex(t => t.id === team.id);
                const offX = (subIdx - (sameSpot.length - 1) / 2) * 13;
                const offY = (subIdx % 2 === 0 ? -1 : 1) * (sameSpot.length > 1 ? 6 : 0);

                const tokenEl = document.getElementById(`carToken_${team.id}`);
                const rotateEl = document.getElementById(`carRotate_${team.id}`);
                const innerEl = document.getElementById(`carInner_${team.id}`);

                if (tokenEl) tokenEl.setAttribute('transform', `translate(${curr.x + offX}, ${curr.y + offY})`);
                if (rotateEl) rotateEl.setAttribute('transform', `rotate(${angleDeg.toFixed(1)})`);
                if (innerEl) {
                    if (team.id === activeTeamId) innerEl.classList.add('car-active-pulse');
                    else innerEl.classList.remove('car-active-pulse');
                }
            });
        }

        /* ==========================================================================
           7. MID-ROUTE HIGHWAY SWITCHING (EXITS) & UI UPDATES
           ========================================================================== */
        function selectHighway(newLaneKey) {
            if (gameState.isAnimating) return;
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            const oldLaneKey = activeTeam.highway || 'e311';
            if (oldLaneKey === newLaneKey) return;

            if (activeTeam.step > SHARED_LAST_STEP) {
                setTicker('يمكن تغيير المسار على الطريق المشترك حتى الوصول إلى دبي.');
                return;
            }
            const newRoute = HIGHWAY_ROUTES[newLaneKey];
            const newMax = newRoute.length - 1;
            const mappedStep = activeTeam.step;
            activeTeam.highway = newLaneKey;

            playSound('horn');
            const laneInfo = HIGHWAY_META[newLaneKey];
            const stopInfo = newRoute[mappedStep];
            setTicker(`🔄 "${activeTeam.name}" اختار مسار ${laneInfo.name} عند ${stopInfo.emirate} (محطة ${mappedStep}/${newMax})!`);
            updateUI();
        }

        function updateUI() {
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            const activeRoute = getTeamRoute(activeTeam);
            const maxSteps = activeRoute.length - 1;
            const currentNode = activeRoute[Math.min(activeTeam.step, maxSteps)];
            const activeLane = HIGHWAY_META[activeTeam.highway || 'e311'];

            document.getElementById('roundCounterBadge').textContent = `الجولة ${gameState.round}`;
            document.getElementById('activeTeamCarBadge').innerHTML = activeTeam.vehicle.topDownSvg(activeTeam.color);
            document.getElementById('activeTeamName').textContent = activeTeam.name;
            document.getElementById('activeTeamCarModel').textContent = activeTeam.vehicle.name;
            document.getElementById('activeTeamMoney').textContent = `${activeTeam.money} د.إ`;
            document.getElementById('activeTeamLocation').textContent = `📍 ${currentNode.emirate}`;
            document.getElementById('activeTeamProgress').textContent = `محطة ${activeTeam.step} / ${maxSteps}`;

            const badgeEl = document.getElementById('selectedHighwayBadge');
            badgeEl.textContent = activeLane.shortName;
            badgeEl.className = `text-[10px] font-black px-2 py-0.5 rounded-md ${activeLane.badgeClass}`;

            ['e11', 'e311', 'e611'].forEach(key => {
                const btn = document.getElementById(`btnLane_${key}`);
                if (!btn) return;
                const isSelected = activeLane.id === key;
                const styles = {
                    e11:  isSelected ? 'border-rose-500 bg-rose-50 shadow-md scale-[1.02]' : 'border-stone-200 bg-white hover:border-rose-300 opacity-85',
                    e311: isSelected ? 'border-amber-500 bg-amber-50 shadow-md scale-[1.02]' : 'border-stone-200 bg-white hover:border-amber-300 opacity-85',
                    e611: isSelected ? 'border-emerald-500 bg-emerald-50 shadow-md scale-[1.02]' : 'border-stone-200 bg-white hover:border-emerald-300 opacity-85'
                };
                btn.disabled = gameState.isAnimating || (!isSelected && activeTeam.step > SHARED_LAST_STEP);
                btn.className = `p-2 rounded-xl border-2 transition text-center flex flex-col items-center disabled:opacity-40 disabled:cursor-not-allowed ${styles[key]}`;
            });

            // Skip Turn vs Difficulty Box
            const diffBox = document.getElementById('difficultySelectionBox');
            const hwBox = document.getElementById('highwaySelectorBox');
            const skipBox = document.getElementById('penaltySkipBox');

            if (activeTeam.skipNextTurn) {
                diffBox.classList.add('hidden');
                hwBox.classList.add('hidden');
                skipBox.classList.remove('hidden');
                document.getElementById('penaltySkipIcon').textContent = activeTeam.skipReason === 'tire' ? '🛞' : '⛽';
                document.getElementById('penaltySkipTitle').textContent = activeTeam.skipReason === 'tire' ? 'الموتر مبنّجر!' : 'البترول مخلّص!';
                document.getElementById('penaltySkipDesc').textContent = activeTeam.skipReason === 'tire'
                    ? 'الفريق يبدّل التاير المبنشر هالدور وما يروم يتحرك.'
                    : 'الفريق يتريا تعبئة البترول هالدور وما يروم يتحرك.';
            } else {
                diffBox.classList.remove('hidden');
                hwBox.classList.remove('hidden');
                skipBox.classList.add('hidden');

                document.getElementById('btnDiffEasy').disabled = gameState.isAnimating;
                document.getElementById('btnDiffMedium').disabled = gameState.isAnimating || activeTeam.money < DIFFICULTY_META.medium.cost;
                document.getElementById('btnDiffHard').disabled = gameState.isAnimating || activeTeam.money < DIFFICULTY_META.hard.cost;
            }

            // Update Scoreboard
            const sortedTeams = [...gameState.teams].sort((a, b) => getTeamProgressPct(b) - getTeamProgressPct(a) || b.money - a.money);
            document.getElementById('scoreboardList').innerHTML = sortedTeams.map((t, rank) => {
                const isTurn = t.id === activeTeam.id;
                const tRoute = getTeamRoute(t);
                const loc = tRoute[Math.min(t.step, tRoute.length - 1)].emirate;
                const pct = Math.round(getTeamProgressPct(t) * 100);
                const tLane = HIGHWAY_META[t.highway || 'e311'];

                return `
                    <div class="p-3 rounded-2xl border-2 transition ${isTurn ? 'border-amber-500 bg-amber-50/90 shadow-md' : 'border-stone-200 bg-stone-50'}">
                        <div class="flex items-center justify-between gap-2 mb-1.5">
                            <div class="flex items-center gap-2 min-w-0">
                                <span class="w-6 h-6 rounded-full bg-stone-800 text-amber-400 text-xs font-black flex items-center justify-center shrink-0">${rank + 1}</span>
                                <div class="w-10 h-6 shrink-0">${t.vehicle.topDownSvg(t.color)}</div>
                                <div class="truncate">
                                    <div class="font-black text-stone-900 text-xs sm:text-sm truncate flex items-center gap-1">
                                        <span>${t.name}</span>
                                        ${t.skipNextTurn ? '<span title="متوقف هالدور">⚠️</span>' : ''}
                                    </div>
                                    <div class="text-[10px] text-stone-500 font-bold truncate">📍 ${loc} • ${tLane.shortName}</div>
                                </div>
                            </div>
                            <div class="text-left shrink-0">
                                <div class="font-black text-emerald-700 text-xs sm:text-sm">${t.money} د.إ</div>
                                <div class="text-[10px] font-bold text-stone-500">${pct}%</div>
                            </div>
                        </div>
                        <div class="w-full bg-stone-200 h-1.5 rounded-full overflow-hidden">
                            <div class="h-full rounded-full transition-all duration-500" style="width: ${pct}%; background-color: ${t.color}"></div>
                        </div>
                    </div>
                `;
            }).join('');

            updateCarPositions();
        }

        function setTicker(msg) {
            document.getElementById('tickerText').textContent = msg;
        }

        /* ==========================================================================
           8. QUESTION SELECTION, TIMER & ANSWER EVALUATION
           ========================================================================== */
        let currentQuestionObj = null;
        let currentDifficultyKey = 'easy';

        function chooseDifficulty(diffKey) {
            if (gameState.isAnimating) return;
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            const meta = DIFFICULTY_META[diffKey];

            if (activeTeam.money < meta.cost) return;

            // Deduct cost if medium or hard
            if (meta.cost > 0) {
                activeTeam.money -= meta.cost;
                updateUI();
            }

            currentDifficultyKey = diffKey;
            const pool = QUESTION_BANK[diffKey];
            let used = gameState.usedQuestions[diffKey];
            if (used.length >= pool.length) {
                gameState.usedQuestions[diffKey] = [];
                used = gameState.usedQuestions[diffKey];
            }

            const availableIndices = pool.map((_, idx) => idx).filter(idx => !used.includes(idx));
            const chosenIdx = availableIndices[Math.floor(Math.random() * availableIndices.length)];
            used.push(chosenIdx);

            const rawQ = pool[chosenIdx];
            // Shuffle answer options while tracking correct option text
            const correctText = rawQ.options[rawQ.ans];
            const shuffledOptions = [...rawQ.options].sort(() => Math.random() - 0.5);

            currentQuestionObj = {
                cat: rawQ.cat,
                q: rawQ.q,
                options: shuffledOptions,
                correctIndex: shuffledOptions.indexOf(correctText)
            };

            openQuestionModal(meta, currentQuestionObj);
        }

        function openQuestionModal(meta, qObj) {
            document.getElementById('qModalDiffBadge').textContent = meta.label;
            document.getElementById('qModalRewardBadge').textContent = `+${meta.reward} د.إ`;
            document.getElementById('qCategoryLabel').textContent = `📚 ${qObj.cat}`;
            document.getElementById('qQuestionText').textContent = qObj.q;

            const feedbackEl = document.getElementById('qFeedbackBanner');
            feedbackEl.classList.add('hidden');

            const optionsGrid = document.getElementById('qOptionsGrid');
            const letters = ['أ', 'ب', 'ج', 'د'];
            optionsGrid.innerHTML = qObj.options.map((opt, idx) => `
                <button type="button" onclick="submitAnswer(${idx})" id="qOptBtn_${idx}"
                    class="w-full p-3.5 rounded-2xl border-2 border-stone-200 bg-stone-50 hover:bg-amber-50 hover:border-amber-500 transition text-right font-extrabold text-sm sm:text-base text-stone-900 flex items-center gap-3 cursor-pointer">
                    <span class="w-8 h-8 rounded-xl bg-stone-800 text-amber-400 text-xs font-black flex items-center justify-center shrink-0">${letters[idx]}</span>
                    <span>${opt}</span>
                </button>
            `).join('');

            document.getElementById('questionModal').classList.remove('hidden');

            // Start 20s Countdown Timer
            clearInterval(gameState.timerInterval);
            let timeLeft = 20;
            document.getElementById('qTimerDisplay').textContent = timeLeft;
            document.getElementById('qTimerBar').style.width = '100%';

            gameState.timerInterval = setInterval(() => {
                timeLeft--;
                document.getElementById('qTimerDisplay').textContent = Math.max(0, timeLeft);
                document.getElementById('qTimerBar').style.width = `${Math.max(0, (timeLeft / 20) * 100)}%`;

                if (timeLeft <= 0) {
                    clearInterval(gameState.timerInterval);
                    submitAnswer(-1); // Time expired
                }
            }, 1000);
        }

        function submitAnswer(selectedIdx) {
            clearInterval(gameState.timerInterval);
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            const meta = DIFFICULTY_META[currentDifficultyKey];
            const isCorrect = selectedIdx === currentQuestionObj.correctIndex;

            // Disable option buttons and highlight correct/wrong
            currentQuestionObj.options.forEach((_, idx) => {
                const btn = document.getElementById(`qOptBtn_${idx}`);
                if (!btn) return;
                btn.disabled = true;
                if (idx === currentQuestionObj.correctIndex) {
                    btn.className = 'w-full p-3.5 rounded-2xl border-2 border-emerald-600 bg-emerald-100 text-emerald-950 text-right font-black text-sm sm:text-base flex items-center gap-3';
                } else if (idx === selectedIdx) {
                    btn.className = 'w-full p-3.5 rounded-2xl border-2 border-rose-600 bg-rose-100 text-rose-950 text-right font-black text-sm sm:text-base flex items-center gap-3';
                }
            });

            const feedbackEl = document.getElementById('qFeedbackBanner');
            feedbackEl.classList.remove('hidden');

            if (isCorrect) {
                playSound('correct');
                activeTeam.money += meta.reward;
                activeTeam.stats.correctAnswers++;
                feedbackEl.className = 'p-3 rounded-2xl text-center font-black text-sm bg-emerald-100 text-emerald-900 border border-emerald-300';
                feedbackEl.textContent = `✅ كفو عليك يا ${activeTeam.name}! جواب صح (+${meta.reward} د.إ) وبتتقدم ${meta.steps} خطوة!`;

                setTimeout(() => {
                    document.getElementById('questionModal').classList.add('hidden');
                    moveCarStepByStep(activeTeam, meta.steps);
                }, 1300);
            } else {
                playSound('wrong');
                feedbackEl.className = 'p-3 rounded-2xl text-center font-black text-sm bg-rose-100 text-rose-900 border border-rose-300';
                feedbackEl.textContent = selectedIdx === -1
                    ? '⏰ خلص الوقت! بتمون مكانكم هالدور.'
                    : '❌ ما حالفكم الحظ! الإجابة غلط وبتمون مكانكم هالدور.';
                setTicker(`"${activeTeam.name}" ما جاوب صح وتم مكانه في ${getTeamRoute(activeTeam)[activeTeam.step].emirate}.`);

                setTimeout(() => {
                    document.getElementById('questionModal').classList.add('hidden');
                    advanceTurn();
                }, 1500);
            }
        }

        /* ==========================================================================
           9. CAR MOVEMENT, SALIK GATES, SPEED RADARS & RANDOM ROAD HAZARDS
           ========================================================================== */
        const sleep = (ms) => new Promise(res => setTimeout(res, ms));

        function animateRoadSegment(team, path, duration) {
            const token = document.getElementById(`carToken_${team.id}`);
            const rotate = document.getElementById(`carRotate_${team.id}`);
            const lengths = [0];
            for (let i = 1; i < path.length; i++) lengths.push(lengths[i-1] + Math.hypot(path[i].x-path[i-1].x, path[i].y-path[i-1].y));
            const total = lengths[lengths.length - 1];
            token.style.transition = 'none';
            return new Promise(resolve => {
                let start;
                function frame(now) {
                    if (start === undefined) start = now;
                    const progress = Math.min(1, (now - start) / duration), distance = total * progress;
                    let i = 1;
                    while (i < lengths.length - 1 && lengths[i] < distance) i++;
                    const a = path[i-1], b = path[i], span = lengths[i] - lengths[i-1];
                    const t = span ? (distance - lengths[i-1]) / span : 0;
                    token.setAttribute('transform', `translate(${a.x + (b.x-a.x)*t}, ${a.y + (b.y-a.y)*t})`);
                    rotate.setAttribute('transform', `rotate(${Math.atan2(b.y-a.y, b.x-a.x) * 180 / Math.PI})`);
                    if (progress < 1) requestAnimationFrame(frame);
                    else { token.style.transition = ''; resolve(); }
                }
                requestAnimationFrame(frame);
            });
        }

        async function moveCarStepByStep(team, stepsToMove) {
            gameState.isAnimating = true;
            updateUI();

            const activeLane = HIGHWAY_META[team.highway || 'e311'];
            const activeRoute = getTeamRoute(team);
            const maxStep = activeRoute.length - 1;

            let passedSalik = false;
            let passedRadar = false;
            let hitHazard = false;

            for (let s = 0; s < stepsToMove; s++) {
                if (team.step >= maxStep) break;
                playSound('step');
                await animateRoadSegment(team, activeRoute[team.step + 1].path, 520);
                team.step++;
                updateUI();

                const node = activeRoute[team.step];
                if (node.type === 'salik') passedSalik = true;
                if (node.type === 'radar') passedRadar = true;
                if (node.type === 'hazard') hitHazard = true;

                if (team.step >= maxStep) {
                    gameState.isAnimating = false;
                    triggerVictory(team);
                    return;
                }
            }

            const currentNode = activeRoute[team.step];
            setTicker(`"${team.name}" وصل ${currentNode.emirate} (محطة ${team.step}/${maxStep}) على ${activeLane.name}.`);

            // 1. Check Salik Gate
            if (passedSalik && Math.random() < activeLane.salikChance) {
                playSound('salik');
                const toll = Math.min(team.money, 50);
                team.money -= toll;
                team.stats.salikPaid += toll;
                updateUI();
                setTicker(`🚧 بوابة سالك! انخصم 50 درهم من "${team.name}".`);
                await sleep(900);
            }

            // 2. Check Speed Radar ("زخّك الرادار!")
            if (passedRadar && Math.random() < activeLane.radarChance) {
                triggerRadarFlash();
                playSound('radar');
                const fine = Math.min(team.money, 100);
                team.money -= fine;
                team.stats.radarFines += fine;
                updateUI();
                setTicker(`📸 زخّك الرادار يا "${team.name}"! مخالفة سرعة -100 درهم.`);
                await sleep(1100);
            }

            // 3. Check Random Road Hazard (Tire Puncture or Out of Fuel)
            if (hitHazard && Math.random() < activeLane.hazardChance) {
                gameState.isAnimating = false;
                openRoadHazardModal(team);
                return;
            }

            gameState.isAnimating = false;
            advanceTurn();
        }

        function triggerRadarFlash() {
            const overlay = document.getElementById('radarFlashOverlay');
            overlay.classList.remove('radar-flash-active');
            void overlay.offsetWidth; // Reflow to restart animation
            overlay.classList.add('radar-flash-active');
        }

        function openRoadHazardModal(team) {
            playSound('hazard');
            const isTire = Math.random() < 0.5;
            const hazardType = isTire ? 'tire' : 'fuel';

            document.getElementById('eventModalIcon').textContent = isTire ? '🛞' : '⛽';
            document.getElementById('eventModalTitle').textContent = isTire ? 'بنّجر التاير في نص الخط!' : 'خلّص البترول عنكم!';
            document.getElementById('eventModalDesc').textContent = isTire
                ? `ضرب التاير على "${team.name}"! تقدر تدفع 80 درهم حق راعي البنجر يصلحه الحين، أو تفوّت دورك الياي لين تبدلونه.`
                : `فضى التانكي على "${team.name}"! تقدر تدفع 80 درهم حق محطة بترول متنقلة تفوّل الموتر الحين، أو تفوّت دورك الياي.`;

            const canPay = team.money >= 80;
            const actionsBox = document.getElementById('eventModalActions');
            actionsBox.innerHTML = `
                <button type="button" onclick="resolveHazard('${hazardType}', true)" ${canPay ? '' : 'disabled'}
                    class="flex-1 py-3 px-4 rounded-2xl bg-emerald-600 hover:bg-emerald-500 text-white font-black text-xs sm:text-sm shadow transition disabled:opacity-40 cursor-pointer">
                    💸 ادفع 80 د.إ وصلّح الحين
                </button>
                <button type="button" onclick="resolveHazard('${hazardType}', false)"
                    class="flex-1 py-3 px-4 rounded-2xl bg-stone-800 hover:bg-stone-700 text-amber-400 font-black text-xs sm:text-sm shadow transition cursor-pointer">
                    ⏳ فوّت الدور الياي
                </button>
            `;

            document.getElementById('roadEventModal').classList.remove('hidden');
        }

        function resolveHazard(hazardType, paidNow) {
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            document.getElementById('roadEventModal').classList.add('hidden');

            if (paidNow && activeTeam.money >= 80) {
                activeTeam.money -= 80;
                playSound('correct');
                setTicker(`🛠️ "${activeTeam.name}" دفع 80 درهم وصلّح الموتر بسرعة!`);
            } else {
                activeTeam.skipNextTurn = true;
                activeTeam.skipReason = hazardType;
                setTicker(`⚠️ "${activeTeam.name}" بيتوقف الدور الياي بسبب ${hazardType === 'tire' ? 'البنجر' : 'نفاذ البترول'}.`);
            }

            advanceTurn();
        }

        function acknowledgeSkipTurn() {
            const activeTeam = gameState.teams[gameState.currentTurnIndex];
            activeTeam.skipNextTurn = false;
            activeTeam.skipReason = '';
            setTicker(`✅ "${activeTeam.name}" خلّص تصليح موتره وبيكون جاهز في الجولة الياية!`);
            advanceTurn();
        }

        function advanceTurn() {
            gameState.currentTurnIndex = (gameState.currentTurnIndex + 1) % gameState.teams.length;
            if (gameState.currentTurnIndex === 0) {
                gameState.round++;
            }
            updateUI();
        }

        /* ==========================================================================
           10. VICTORY & MODALS MANAGEMENT
           ========================================================================== */
        function triggerVictory(winnerTeam) {
            playSound('win');
            updateUI();

            document.getElementById('winnerTeamHeadline').textContent = `${winnerTeam.name} على متن ${winnerTeam.vehicle.name}`;

            const ranked = [...gameState.teams].sort((a, b) => getTeamProgressPct(b) - getTeamProgressPct(a) || b.money - a.money);
            const medals = ['🥇', '🥈', '🥉', '4️⃣'];

            document.getElementById('finalStandingsBox').innerHTML = ranked.map((t, idx) => {
                const maxSt = getTeamRoute(t).length - 1;
                return `
                    <div class="flex items-center justify-between p-3 rounded-2xl bg-white border border-stone-200 shadow-sm">
                        <div class="flex items-center gap-2.5">
                            <span class="text-xl">${medals[idx] || '🏁'}</span>
                            <div>
                                <div class="font-black text-stone-900 text-sm">${t.name}</div>
                                <div class="text-[11px] font-bold text-stone-500">إجابات صح: ${t.stats.correctAnswers} • مخالفات وسالك: ${t.stats.radarFines + t.stats.salikPaid} د.إ</div>
                            </div>
                        </div>
                        <div class="text-left">
                            <div class="font-black text-emerald-700 text-sm">${t.money} د.إ</div>
                            <div class="text-[11px] font-bold text-stone-500">محطة ${t.step}/${maxSt}</div>
                        </div>
                    </div>
                `;
            }).join('');

            document.getElementById('victoryModal').classList.remove('hidden');
        }

        function openRulesModal() {
            document.getElementById('rulesModal').classList.remove('hidden');
        }

        function closeRulesModal() {
            document.getElementById('rulesModal').classList.add('hidden');
        }

        function confirmResetGame() {
            document.getElementById('confirmResetModal').classList.remove('hidden');
        }

        function closeConfirmReset() {
            document.getElementById('confirmResetModal').classList.add('hidden');
        }

        function resetToLobby() {
            clearInterval(gameState.timerInterval);
            document.getElementById('victoryModal').classList.add('hidden');
            document.getElementById('confirmResetModal').classList.add('hidden');
            document.getElementById('questionModal').classList.add('hidden');
            document.getElementById('roadEventModal').classList.add('hidden');
            document.getElementById('gameScreen').classList.add('hidden');
            document.getElementById('restartBtnHeader').classList.add('hidden');
            document.getElementById('setupScreen').classList.remove('hidden');
            renderSetupCards();
        }

        // Initialize Lobby on Page Load
        window.addEventListener('DOMContentLoaded', initLobby);
    </script>
</body>
</html>
