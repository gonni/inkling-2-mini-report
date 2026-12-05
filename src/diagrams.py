"""Hand-laid SVG diagrams. Colour roles: orange = frontier model, blue = Inkling, aqua = harness, violet = generative models."""
from base import L, svg, text, box, arrow, parrow, pill


def setup():
    o = ""
    o += '<rect x="20" y="36" width="270" height="300" rx="14" class="zone"/>'
    o += text(38, 60, L("Mac — 작업 PC", "Mac — workstation"), "th")
    o += box(40, 82, 230, 74, L("Claude (Fable · Opus)", "Claude (Fable · Opus)"), L("방향 · 설계 · 계약서 · 판정", "direction · design · contracts · review"), "b2")
    o += arrow(155, 158, 155, 202, "o")
    o += text(165, 186, L("지시 · 계약서", "tasks · contracts"), "tl")
    o += box(40, 206, 230, 104, L("루프를 돌리는 쪽", "The loop runner"), L("자체 하네스 (11-28)\nInkForge (11-29 ~ 12-02)\nopencode (12-02 ~ 12-04)", "own harness (11-28)\nInkForge (11-29 – 12-02)\nopencode (12-02 – 12-04)"), "b3")
    o += '<rect x="340" y="36" width="540" height="300" rx="14" class="zone"/>'
    o += text(358, 60, L("gpu2 — Ubuntu 24.04 · Ryzen 5 9600X · RAM 60GB", "gpu2 — Ubuntu 24.04 · Ryzen 5 9600X · 60 GB RAM"), "th")
    o += box(530, 74, 330, 96, L("GPU1 · RTX PRO 5000 Blackwell 48GB", "GPU1 · RTX PRO 5000 Blackwell 48 GB"), L("vLLM nightly · Inkling 2 Mini (NVFP4)\n맥락 1,048,576 토큰 · 동시 16 · 300W", "vLLM nightly · Inkling 2 Mini (NVFP4)\n1,048,576-token context · 16 seqs · 300 W"), "b1")
    o += box(530, 184, 330, 86, L("GPU0 · RTX 5070 Ti 16GB", "GPU0 · RTX 5070 Ti 16 GB"), L("ComfyUI 그림 · TRELLIS.2 3D · Blender\n(무거운 3D는 GPU1을 잠시 빌림)", "ComfyUI images · TRELLIS.2 3D · Blender\n(heavy 3D borrows GPU1 for a while)"), "b7")
    o += box(530, 284, 330, 38, None, L("자원 조정: lease → broker → gpuq (VRAM·RAM 예약)", "Scheduling: lease → broker → gpuq (VRAM + RAM)"), "b0")
    o += arrow(272, 232, 526, 126, "b")
    o += text(352, 164, L("OpenAI 호환 API", "OpenAI-compatible API"), "tl")
    o += arrow(272, 276, 526, 232, "n")
    o += text(372, 268, L("그림 · 3D 생성 요청", "image / 3D jobs"), "tl")
    return svg(900, 350, o, L("실험 환경 구성도", "Test setup"))


def timeline():
    days = ["11-27", "11-28", "11-29", "11-30", "12-01", "12-02", "12-03", "12-04", "12-05"]
    x0, dw = 200, 76

    def X(d, h=0.0):
        return x0 + (d + h / 24) * dw

    o = ""
    for i, d in enumerate(days):
        o += f'<line x1="{X(i)}" y1="34" x2="{X(i)}" y2="236" class="grid"/>'
        o += text(X(i) + dw / 2, 26, d, "tx", "middle")
    o += f'<line x1="{X(9)}" y1="34" x2="{X(9)}" y2="236" class="grid"/>'
    rows = [
        (L("Inkling 서빙 (GPU1)", "Inkling serving (GPU1)"), 0, 12, 7, 20, "s1", 0.35),
        (L("① 자체 하네스", "① Own harness"), 1, 8.3, 1, 18.9, "s3", 1),
        (L("② InkForge 46회", "② InkForge, 46 runs"), 2, 20.5, 5, 21, "s3", 1),
        (L("③ opencode + Inkling", "③ opencode + Inkling"), 5, 21, 7, 19.9, "s3", 1),
        (L("(이후) opencode + Qwen4", "(after) opencode + Qwen4"), 7, 20.5, 8, 13.2, "sm", 1),
    ]
    y = 44
    for label, d1, h1, d2, h2, cls, op in rows:
        o += text(x0 - 12, y + 15, label, "t", "end")
        xa, xb = X(d1, h1), X(d2, h2)
        o += f'<rect x="{xa:.1f}" y="{y}" width="{xb - xa:.1f}" height="20" rx="4" class="{cls}" opacity="{op}"/>'
        y += 38
    ev = [
        (X(2, 0.3), L("11-29 00:18 전원 차단 (750W PSU)", "11-29 00:18 PSU trip (750 W)"), 256, "start"),
        (X(6, 12), L("12-03 PSU 1000W 교체 · GPU1 300W", "12-03 1000 W PSU · GPU1 back to 300 W"), 274, "end"),
        (X(7, 21.1), L("12-04 21:06 InkForge 중단 · 주력 모델을 Qwen4로", "12-04 21:06 InkForge retired · main model → Qwen4"), 292, "end"),
    ]
    for x, lab, ly, anc in ev:
        o += f'<line x1="{x:.1f}" y1="34" x2="{x:.1f}" y2="{ly - 12}" class="axis" stroke-dasharray="3 3"/>'
        o += f'<circle cx="{x:.1f}" cy="{ly - 12}" r="3.5" class="s8"/>'
        o += text(x + 8, ly - 8, lab, "tl", "start") if anc == "start" else text(x - 8, ly - 8, lab, "tl", "end")
    return svg(900, 304, o, L("일주일 타임라인", "Timeline of the week"))


def three_ways():
    cols = [
        (L("① 자체 하네스", "① Own harness"), L("11-28 · healing_alone", "11-28 · healing_alone"),
         [(L("Claude가 계약서를 씀", "Claude writes contracts"), "b2"),
          (L("Inkling × 4~16\n계약서 하나 = 파일 하나", "Inkling × 4–16\none contract = one file"), "b1"),
          (L("하네스가 빌드·검사\n실패한 작업자만 다시", "Harness builds & checks\nre-runs only failed workers"), "b3"),
          (L("Claude가 화면을 판정", "Claude judges the screen"), "b2")],
         L("R5: 16개 동시 13.1분, 빌드 오류 0", "R5: 16 in parallel, 13.1 min, 0 build errors")),
        (L("② InkForge (자율 에이전트)", "② InkForge (autonomous agent)"), L("11-29 ~ 12-02 · 46회 실행", "11-29 – 12-02 · 46 runs"),
         [(L("사용자 지시 한 줄", "One-line instruction"), "b0"),
          (L("명세 → 계획 → 개발 × N\n(모두 Inkling)", "spec → plan → develop × N\n(all Inkling)"), "b1"),
          (L("검증 → 고치기 반복\n(판정도 Inkling)", "verify → fix loop\n(Inkling judges too)"), "b1"),
          (L("보고서", "Report"), "b0")],
         L("게임 품질 과제 20건 중 합격 10, 중앙값 40분", "Game-quality tasks: 10/20 pass, median 40 min")),
        (L("③ opencode (대화형 코딩 에이전트)", "③ opencode (interactive agent)"), L("12-02 ~ 12-04 · 13 세션", "12-02 – 12-04 · 13 sessions"),
         [(L("사용자·Claude 지시", "User / Claude instructions"), "b0"),
          (L("Inkling 한 세션이\n읽기·셸·빌드·캡처 반복", "One Inkling session loops\nread · shell · build · capture"), "b1"),
          (L("감독 Claude가 보다가 개입", "Supervising Claude steps in"), "b2"),
          (L("사람이 화면을 보고 반려", "Human reviews, rejects"), "b0")],
         L("벽시계 81.8시간 중 가동 28.5시간", "81.8 h wall clock, 28.5 h active")),
    ]
    o = ""
    for i, (title, sub, steps, stat) in enumerate(cols):
        x = 14 + i * 296
        o += f'<rect x="{x}" y="10" width="282" height="352" rx="14" class="bs"/>'
        o += text(x + 141, 36, title, "th", "middle")
        o += text(x + 141, 54, sub, "ts", "middle")
        y = 70
        for j, (s, cls) in enumerate(steps):
            o += box(x + 22, y, 238, 50, s, None, cls, 9, "t")
            if j < len(steps) - 1:
                o += arrow(x + 141, y + 50, x + 141, y + 68, "n")
            y += 68
        o += pill(x + 14, 330, 254, stat)
    return svg(900, 372, o, L("이번 주에 쓴 세 가지 작업 방식", "Three ways of working used this week"))


def single_vs_contract():
    o = ""
    o += '<rect x="14" y="10" width="420" height="270" rx="14" class="bs"/>'
    o += text(224, 36, L("에이전트 하나가 작업서 하나를 끝까지", "One agent owns a whole task"), "th", "middle")
    o += text(224, 54, L("11-28 오전 · 최대 200걸음 · 자가 검수", "11-28 morning · up to 200 steps · self-review"), "ts", "middle")
    cx, cy, r = 130, 160, 62
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" class="b1"/>'
    labs = [L("읽기", "read"), L("생각", "think"), L("고치기", "edit"), L("검사", "check")]
    pos = [(cx, cy - r + 22), (cx + r - 26, cy + 5), (cx, cy + r - 14), (cx - r + 26, cy + 5)]
    for (px, py), s in zip(pos, labs):
        o += text(px, py, s, "t", "middle")
    o += parrow(f"M{cx + 30} {cy - 74} A 76 76 0 0 1 {cx + 74} {cy - 26}", "b")
    o += parrow(f"M{cx - 30} {cy + 74} A 76 76 0 0 1 {cx - 74} {cy + 26}", "b")
    o += text(cx, cy + 5, "↻", "tbig", "middle")
    rx = 228
    facts = [
        (L("7개 작업 중 스스로 끝낸 것", "Tasks finished by the agent"), L("1개", "1 of 7")),
        (L("같은 검색 반복", "Same search repeated"), L("122회", "122×")),
        (L("같은 시점 검사 반복", "Same check repeated"), L("45회", "45×")),
        (L("작업 하나에 든 시간", "Time per task"), L("41~87분", "41–87 min")),
        (L("출력 중 생각 비율", "Output that was thinking"), "66~82%"),
    ]
    y = 92
    for k, v in facts:
        o += text(rx, y, k, "ts")
        o += text(rx, y + 17, v, "tv")
        y += 38
    o += '<rect x="466" y="10" width="420" height="270" rx="14" class="bs"/>'
    o += text(676, 36, L("계약서 하나 = 파일 하나, 16개 동시", "One contract = one file, 16 in parallel"), "th", "middle")
    o += text(676, 54, L("11-28 오후 R5 · 작업자당 최대 14걸음 · 하네스가 검사", "11-28 afternoon, round R5 · ≤14 steps/worker · harness checks"), "ts", "middle")
    o += box(486, 76, 84, 170, L("계약서\n16장", "16\ncontracts"), None, "b2", 9, "th")
    o += arrow(572, 160, 598, 160, "n")
    for i in range(16):
        gx = 604 + (i % 4) * 32
        gy = 84 + (i // 4) * 40
        done = i < 12
        o += f'<rect x="{gx}" y="{gy}" width="24" height="30" rx="5" class="{"s1" if done else "b1"}"/>'
    o += arrow(734, 160, 760, 160, "n")
    o += box(764, 108, 104, 104, L("빌드 ·\n검사 관문", "build &\ncheck gate"), L("오류 0", "0 errors"), "b3", 9, "th")
    o += f'<rect x="604" y="252" width="12" height="12" rx="3" class="s1"/>'
    o += text(622, 262, L("스스로 완료 12", "declared done 12"), "tl")
    o += f'<rect x="734" y="252" width="12" height="12" rx="3" class="b1"/>'
    o += text(752, 262, L("작성은 했으나 미선언 4", "written, not declared 4"), "tl")
    o += pill(754, 220, 124, L("13.1분 · 405 tok/s", "13.1 min · 405 tok/s"))
    return svg(900, 292, o, L("같은 모델, 다른 작업 단위", "Same model, different unit of work"))


def mist():
    o = ""
    steps = [
        (L("1~3차 · R3·R4", "Attempts 1–3 · R3, R4"),
         L("「soft particles로\n안개를 만든다」", "\"Make mist with\nsoft particles\""),
         L("+ 「5걸음 안에 write_file」", "+ \"write_file within 5 steps\""),
         L("결과: 한 줄도 안 씀\n(생각 96~97%, three.js 내부만 읽음)", "Result: nothing written\n(96–97% thinking, read three.js internals)"), "b8"),
        (L("4차 · R5 H01", "Attempt 4 · R5 H01"),
         L("「Do NOT research.\nImplement exactly this」", "\"Do NOT research.\nImplement exactly this\""),
         L("판 130×260 · 높이 5단 · smoothstep(0.42, 0.78)\n층별 불투명도 · OWNS 파일 하나", "planes 130×260 · 5 heights · smoothstep(0.42, 0.78)\nper-layer opacity · one OWNS file"),
         L("결과: 한 번에 작성, 빌드 통과", "Result: written in one go, build passes"), "b3"),
    ]
    x = 14
    for i, (head, instr, extra, res, rcls) in enumerate(steps):
        w = 420
        o += f'<rect x="{x}" y="10" width="{w}" height="250" rx="14" class="bs"/>'
        o += text(x + 20, 38, head, "th")
        o += box(x + 20, 52, w - 40, 64, instr, None, "b2", 9, "t")
        o += text(x + 20, 140, extra, "ts", "start", 15)
        o += box(x + 20, 176, w - 40, 66, res, None, rcls, 9, "t")
        if i == 0:
            o += arrow(x + w + 2, 135, x + w + 28, 135, "n")
        x += 452
    return svg(900, 272, o, L("같은 안개 효과, 지시만 바꿨을 때", "Same mist effect, different instructions"))


def contract_anatomy():
    rows = [
        ("OWNS", L("이 작업자가 쓸 파일 하나", "the one file this worker may write"), L("병렬 작업자끼리 서로 깨뜨림", "parallel workers breaking each other")),
        (L("인터페이스", "Interface"), L("export 이름 · 반환 모양 · 쓸 함수", "export names · return shape · helpers to use"), L("다른 모듈과 안 맞는 API", "APIs that don't fit other modules")),
        (L("숫자", "Numbers"), L("28그루 · 간격 ≥ 8 m · 높이 −2.4~−0.35", "28 trees · spacing ≥ 8 m · height −2.4…−0.35"), L("「적당히」 지어낸 크기·개수", "made-up sizes and counts")),
        (L("구현 방법", "Method"), L("「Do NOT research」 + 쓸 API 지정", "\"Do NOT research\" + the API to use"), L("라이브러리 내부만 읽다 끝남", "endless reading of library internals")),
        (L("합격 조건", "Acceptance"), L("삼각형 ≤ 65만 · 콘솔 오류 0 · 검사 통과", "triangles ≤ 650K · 0 console errors · gate passes"), L("판정할 수 없는 「더 좋게」", "unjudgeable \"make it better\"")),
        (L("금지", "Forbidden"), L("범위 줄이기 · 도형으로 대신 만들기", "cutting scope · faking with primitives"), L("싼 쪽으로 빠져나감", "taking the cheap way out")),
        (L("걸음 예산", "Step budget"), L("읽기 ≤ 3 · 5걸음 안에 쓰기", "≤ 3 reads · write within 5 steps"), L("쓰지 않고 한도까지 생각", "thinking until the limit, writing nothing")),
    ]
    o = ""
    o += text(20, 22, L("계약서에 들어가는 것", "What goes in a contract"), "th")
    o += text(600, 22, L("이것이 없을 때 실제로 본 실패", "Failure seen when it was missing"), "th")
    y = 36
    for name, what, fail in rows:
        o += f'<rect x="20" y="{y}" width="130" height="36" rx="8" class="b3"/>'
        o += text(85, y + 23, name, "th", "middle")
        o += f'<rect x="150" y="{y}" width="410" height="36" rx="8" class="bs"/>'
        o += text(166, y + 23, what, "t")
        o += arrow(566, y + 18, 594, y + 18, "r")
        o += text(600, y + 23, fail, "t")
        y += 44
    return svg(900, y + 4, o, L("계약서의 구성과 각 항목이 막은 실패", "Anatomy of a contract and the failure each part prevents"))


def hybrid():
    o = ""
    o += '<rect x="14" y="10" width="872" height="104" rx="14" class="b2"/>'
    o += text(34, 36, L("프론티어 모델 (Fable · Opus · Astra 등) — 적게, 드물게, 비싼 판단만", "Frontier model (Fable · Opus · Astra …) — few, rare, expensive judgements"), "th")
    items = [L("방향 · 설계", "Direction · design"), L("계약서 템플릿", "Contract templates"), L("루프 설계\n(합격 조건 · 멈춤 규칙)", "Loop design\n(acceptance · stop rules)"), L("예외 · 화면 판정", "Exceptions · visual review")]
    for i, s in enumerate(items):
        o += box(34 + i * 212, 50, 196, 50, s, None, "bs", 9, "t")
    o += '<rect x="14" y="160" width="872" height="104" rx="14" class="b3"/>'
    o += text(34, 186, L("하네스 — 코드로 돌리는 부분 (LLM 토큰 0)", "Harness — plain code (zero LLM tokens)"), "th")
    items = [L("작업 나누기\n(파일 주인)", "Split work\n(file ownership)"), L("동시 실행 8~16", "Run 8–16 at once"), L("빌드 · 검사 관문", "Build & check gates"), L("회귀 지표\n(refcheck)", "Regression metric\n(refcheck)"), L("멈춤 규칙\n(반복 · 정체 · 걸음)", "Stop rules\n(repeat · stall · steps)"), L("진행판\n(통과율 · tok)", "Progress board\n(pass rate · tok)")]
    for i, s in enumerate(items):
        o += box(34 + i * 141, 200, 129, 54, s, None, "bs", 9, "ts")
    o += '<rect x="14" y="310" width="580" height="96" rx="14" class="b1"/>'
    o += text(34, 336, L("Inkling 2 Mini × 8~16 — 대량 토큰 (RTX PRO 5000 한 장)", "Inkling 2 Mini × 8–16 — bulk tokens (one RTX PRO 5000)"), "th")
    items = [L("단위 구현", "Unit implementation"), L("오류 글 보고 고치기", "Fix from error text"), L("긴 원문 읽기 · 요약", "Summarise long input")]
    for i, s in enumerate(items):
        o += box(34 + i * 186, 350, 172, 42, s, None, "bs", 9, "t")
    o += '<rect x="614" y="310" width="272" height="96" rx="14" class="b7"/>'
    o += text(634, 336, L("생성 모델 (GPU0 · GPU1)", "Generative models (GPU0 · GPU1)"), "th")
    o += box(634, 350, 232, 42, L("그림 · 3D 자산", "Images · 3D assets"), None, "bs", 9, "t")
    o += arrow(300, 114, 300, 158, "o")
    o += text(310, 142, L("계약서 (작고 드묾)", "contracts (small, rare)"), "tl")
    o += arrow(600, 158, 600, 116, "g")
    o += text(610, 142, L("요약 · 실패만 올림", "only summaries & failures go up"), "tl")
    o += arrow(250, 264, 250, 308, "g")
    o += text(260, 292, L("작업 배분", "dispatch"), "tl")
    o += arrow(470, 308, 470, 266, "b")
    o += text(480, 292, L("코드 · 결과", "code · results"), "tl")
    o += arrow(750, 264, 750, 308, "g")
    o += text(760, 292, L("자산 요청", "asset jobs"), "tl")
    return svg(900, 416, o, L("권장 하이브리드 구조", "Recommended hybrid structure"))
