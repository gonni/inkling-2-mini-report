"""Build ko.html and en.html from one source so numbers and figures never drift apart.
Run:  python3.12+ src/build.py   (from the inkling-report folder)"""
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
import base
from base import L, fig, table, callout, h2, hbars, grouped_hbars, stacked, columns
import diagrams as D

OUT = os.path.join(os.path.dirname(__file__), "..")
N = [0]


def F(inner, cap, **kw):
    N[0] += 1
    return fig(N[0], inner, cap, **kw)


def q(text_ko, when, text_en=None):
    """User quote. Korean original in both editions; English edition adds a translation."""
    if base.LANG == "ko":
        return f"<blockquote>「{text_ko}」<cite>— {when}</cite></blockquote>"
    return f"<blockquote>“{text_en}”<cite>— {when} (translated from Korean)</cite></blockquote>"


def body():
    o = []
    a = o.append

    # ------------------------------------------------------------------ hero
    a(f"""<header class="hero">
<div class="kicker">{L("현장 보고서 · 로컬 LLM", "Field report · Local LLM")}
<span class="lang">{L('<a href="en.html">English</a>', '<a href="ko.html">한국어</a>')}</span></div>
<h1>{L("Inkling 2 Mini로 게임을 만든 일주일", "A week of building games with Inkling 2 Mini")}</h1>
<p class="sub">{L("RTX PRO 5000 48GB 한 장에 올린 26B 오픈 모델에게 게임 코딩을 맡겨 본 기록입니다. 품질·속도·비용을 재고, 어떻게 써야 하는지 정리했습니다.",
"What happened when a 26B open-weight model on a single RTX PRO 5000 (48 GB) was asked to write game code — quality, speed and cost as measured, and how it should be used.")}</p>
<div class="meta"><span class="chip">{L("기간 2026-11-27 ~ 12-04", "Period 2026-11-27 – 12-04")}</span>
<span class="chip">vLLM nightly · NVFP4 · 1M context</span>
<span class="chip">{L("게임 4개 · 실행·세션 약 70회", "4 games · ~70 runs and sessions")}</span>
<span class="chip">{L("작성 2026-12-05 · gonni", "Written 2026-12-05 · gonni")}</span></div>
</header>""")

    # ------------------------------------------------------------------ TL;DR
    a(f"""<section class="tldr">
<div class="card"><div class="n">{L("결론 1", "FINDING 1")}</div><h3>{L("프론티어급을 기대하면 안 된다", "Do not expect frontier quality")}</h3>
<p>{L("공개 종합 점수 44 대 69~70(Vals Index). 처음부터 만든 게임은 기능은 돌았지만 품질은 불합격이었습니다. 정해진 것을 구현하는 일은 잘하고, 무엇을 만들지와 다 됐는지는 판단하지 못합니다.",
"Composite score 44 vs 69–70 (Vals Index). The game it built from scratch ran but failed on quality. It implements well-specified work; it cannot decide what to build or whether it is done.")}</p></div>
<div class="card"><div class="n">{L("결론 2", "FINDING 2")}</div><h3>{L("프롬프트와 루프 설계가 결과를 정한다", "Prompts and loop design decide the outcome")}</h3>
<p>{L("같은 안개 효과를 열린 지시로 세 번 맡겼을 때는 모두 실패했고, 수치와 구현 방법을 못 박은 계약서로는 한 번에 끝냈습니다. 에이전트 하나에 작업서를 통째로 맡기면 7개 중 1개만 끝났고, 계약서 16개를 동시에 돌리면 13분 만에 빌드 오류 0이었습니다.",
"The same mist effect failed three times with open instructions and succeeded at once with a contract that fixed numbers and method. One agent per task finished 1 of 7; 16 contracts in parallel took 13 minutes with zero build errors.")}</p></div>
<div class="card"><div class="n">{L("결론 3", "FINDING 3")}</div><h3>{L("opencode에 통째로 맡기면 길고, 품질이 안 나오고, 진행을 알 수 없다", "Handing everything to opencode is slow, low-quality and opaque")}</h3>
<p>{L("벽시계 81.8시간 중 실제 가동은 28.5시간이었습니다. 한 세션이 2,130턴 동안 main.js를 247번 고쳤고, 목표 달성은 43번 중 0번이었습니다. 턴의 82~100%가 설명 없는 도구 호출이라 진행 상황을 알 수 없었습니다.",
"81.8 h wall clock for 28.5 h of actual work. One session ran 2,130 turns and edited main.js 247 times, meeting the target 0 of 43 times. 82–100% of turns were tool calls with no explanation, so progress could not be read.")}</p></div>
<div class="card"><div class="n">{L("결론 4", "FINDING 4")}</div><h3>{L("하이브리드라면 토큰 비용을 줄일 수 있다(조건부)", "A hybrid can cut token cost (with conditions)")}</h3>
<p>{L("설계·계약서·루프·판정은 프론티어 모델이, 단위 구현은 Inkling이 맡는 구조입니다. 이번 주 Inkling이 처리한 토큰을 API로 냈다면 Opus 5.5 단가로 약 $735였습니다. 단, 감독에 드는 토큰이 작아야 남습니다. 이번 주 하네스는 아직 그 조건을 채우지 못했습니다.",
"Frontier model for design, contracts, loop and judgement; Inkling for unit implementation. The tokens Inkling processed this week would have cost about $735 at Opus 5.5 API prices — but the saving only holds if supervision stays small, which this week's harness did not yet achieve.")}</p></div>
</section>""")

    a(f"""<div class="kpis">
<div class="kpi"><b>142 tok/s</b><span>{L("요청 1개 생성 속도 (CUDA 그래프)", "single-stream decode (CUDA graphs)")}</span></div>
<div class="kpi"><b>~450 tok/s</b><span>{L("16개 동시 합계 디코딩", "aggregate decode, 16 streams")}</span></div>
<div class="kpi"><b>1,048,576</b><span>{L("맥락 길이 · 102만 토큰 문항 3/3", "context · 3/3 on a 1.02M-token test")}</span></div>
<div class="kpi"><b>0.185 kWh</b><span>{L("출력 100만 토큰당 GPU 전력량", "GPU energy per 1M output tokens")}</span></div>
</div>""")

    toc = [("s1", L("일주일 한눈에 보기", "The week at a glance")),
           ("s2", L("결론 1 · 프론티어급이 아니다", "Finding 1 · Not frontier-class")),
           ("s3", L("결론 2 · 프롬프트와 루프가 결과를 정한다", "Finding 2 · Prompts and loops decide")),
           ("s4", L("결론 3 · opencode에 통째로 맡길 때", "Finding 3 · Handing it all to opencode")),
           ("s5", L("결론 4 · 하이브리드와 토큰 비용", "Finding 4 · Hybrid and token cost")),
           ("s6", L("ML 장비 관점: RTX PRO 5000에서 서빙하기", "Infra view: serving on an RTX PRO 5000")),
           ("s7", L("권장 운영 방식", "Recommended practice")),
           ("s8", L("이 분석의 한계", "Limits of this analysis"))]
    a(f'<nav class="toc"><b>{L("차례", "Contents")}</b><ol>' + "".join(f'<li><a href="#{i}">{t}</a></li>' for i, t in toc) + "</ol></nav>")

    # ------------------------------------------------------------------ 1
    a(h2(1, "s1", L("일주일 한눈에 보기", "The week at a glance"),
         L("집에 둔 GPU 서버 한 대에 로컬 모델을 올렸습니다. 그리고 그 모델에게 세 가지 방식으로 게임 코딩을 맡겼습니다.",
           "One home GPU server, one local model, and three different ways of asking it to write game code.")))
    a(F(D.setup(), L("실험 환경. Mac에서 루프를 돌리고, gpu2의 GPU1(RTX PRO 5000)이 Inkling을 상시 서빙했습니다. 그림·3D 자산은 GPU0이 만들었습니다.",
                     "Setup. Loops ran on the Mac; GPU1 (RTX PRO 5000) on the server gpu2 served Inkling full-time while GPU0 generated image and 3D assets."), wide=True))
    a(f"""<p>{L("<b>Inkling 2 Mini</b>는 Thinking Machines가 2026-11-20에 공개한 모델입니다(Apache 2.0). 전체 26B 중 토큰마다 5.4B만 쓰는 MoE이고, 24층 가운데 12층을 세 번 도는 루프 구조입니다. 맥락은 100만 토큰이고 글과 그림을 입력으로 받습니다. 공식 NVFP4 가중치는 약 19GB여서 48GB 카드 한 장에 1M 맥락까지 들어갔습니다.",
"<b>Inkling 2 Mini</b> was released by Thinking Machines on 2026-11-20 under Apache 2.0. It is a 26B-total / 5.4B-active MoE with a looped design (12 of its 24 layers run three times per token), a 1M-token context, and text + image input. The official NVFP4 weights are about 19 GB, so a single 48 GB card fits the full 1M context.")}</p>""")
    a(F(D.timeline(), L("일주일 타임라인. Inkling은 GPU1에 상주했고, 작업 방식은 자체 하네스 → InkForge → opencode 순으로 바뀌었습니다. 12-04 밤부터는 주력 모델이 Qwen4 35B-A3B로 바뀌어, 그 이후는 이 보고서의 범위 밖입니다.",
                        "Timeline. Inkling stayed resident on GPU1 while the way of working moved from the own harness to InkForge to opencode. From the night of 12-04 the main model became Qwen4 35B-A3B; that period is out of scope."), wide=True))
    a(F(D.three_ways(), L("세 가지 작업 방식. 누가 계약서를 쓰고 누가 「됐다」를 판정하는지가 각각 다릅니다.",
                          "The three ways of working differ in who writes the contract and who decides that the work is done."), wide=True))
    a(table([L("방식", "Mode"), L("무엇을 만들었나", "What was built"), L("Inkling이 한 일", "Inkling's share"), L("규모", "Scale")], [
        [L("① 자체 하네스", "① Own harness"), L("healing_alone — 3인칭 명상 산책 게임", "healing_alone — third-person meditative walk"), L("v1~v4 게임 코드 전부 (v5부터 Claude가 다듬음)", "all game code v1–v4 (Claude polished from v5)"), L("호출 1,550 · 출력 259만 토큰 · 하루", "1,550 calls · 2.59M output tok · 1 day")],
        [L("② InkForge", "② InkForge"), L("office_metabus — 사무실 시뮬레이션(처음부터) · doom_multibus_x — 기존 FPS의 건물 그래픽", "office_metabus — office sim (from scratch) · doom_multibus_x — buildings of an existing FPS"), L("명세·계획·개발·검증·보고 전부", "spec, plan, code, verification, report"), L("46회 · 호출 3,695 · 16.8시간", "46 runs · 3,695 calls · 16.8 h")],
        [L("③ opencode", "③ opencode"), L("office_metabus_by_opencode · project_x(우주 게임)", "office_metabus_by_opencode · project_x (space game)"), L("읽기·셸 편집·빌드·캡처 반복", "read, shell-edit, build, capture loops"), L("13 세션 · 5,066턴 · 가동 28.5시간", "13 sessions · 5,066 turns · 28.5 h active")],
    ]))
    a(F(f"""<div class="shots">
<figure><img src="assets/healing-lake.jpg" alt="" loading="lazy" width="960" height="540"><figcaption>{L("healing_alone — 호수", "healing_alone — the lake")}</figcaption></figure>
<figure><img src="assets/healing-camp.jpg" alt="" loading="lazy" width="960" height="540"><figcaption>{L("healing_alone — 캠프 요리", "healing_alone — camp cooking")}</figcaption></figure>
<figure><img src="assets/office-sim.jpg" alt="" loading="lazy" width="960" height="600"><figcaption>{L("office_metabus — InkForge 자율 제작", "office_metabus — built autonomously by InkForge")}</figcaption></figure>
<figure><img src="assets/doom-city.jpg" alt="" loading="lazy" width="960" height="600"><figcaption>{L("doom_multibus_x — 「건물 품질 개선」 실행 뒤", "doom_multibus_x — after a “better buildings” run")}</figcaption></figure>
</div>""", L("결과 화면. 위 두 장은 Inkling이 짠 v1~v4 위에 Claude가 직접 다듬은 판(v9)입니다. 아래 두 장은 Inkling이 혼자 만든 결과로, 사용자는 「퀄리티가 지나치게 떨어집니다」, 「아직도 획일적인 느낌의 건물이 너무 많습니다」라고 평가했습니다. 그림·3D 자산은 모두 gpu2의 생성 모델로 만들었습니다.",
"Screenshots. Top: v9 of healing_alone — Inkling wrote v1–v4 and Claude polished from there. Bottom: Inkling's own results, judged by the owner as “quality is far too low” and “still too many uniform-looking buildings”. All images and 3D assets came from generative models on gpu2."), wide=True))

    # ------------------------------------------------------------------ 2
    a(h2(2, "s2", L("결론 1 · 프론티어급을 기대하면 안 된다", "Finding 1 · Do not expect frontier quality"),
         L("공개 지표와 우리 실측이 같은 방향을 가리킵니다. 명세가 분명한 짧은 일은 쓸 만하고, 길고 열린 일에서는 크게 처집니다.",
           "Public benchmarks and our own logs point the same way: usable on short, well-specified work; far behind on long, open-ended work.")))
    a(F(grouped_hbars([
        ("Vals Index", L("종합 · 45개 모델", "composite · 45 models"), [44.03, 68.70, 70.06]),
        ("Vibe Code Bench", L("앱을 처음부터 만들기", "build an app from scratch"), [58.0, 78.5, 83.5]),
        ("Code Migration", L("코드 이전", "code migration"), [23.16, 80.5, 85.8]),
        ("Terminal-Bench 4.0", L("터미널에서 하는 긴 작업", "long terminal tasks"), [6.57, 65.2, 65.2]),
    ], [("Inkling 2 Mini", "s1"), ("Claude Opus 5.5", "s2"), ("Claude Fable 5.2", "s3")],
        L("Vals AI 점수 비교", "Vals AI score comparison"), fmt=lambda v: f"{v:.1f}"),
        L("제3자(Vals AI)가 같은 방식으로 잰 점수입니다(%, 높을수록 좋음, 2026-12-03 리더보드). Vals Index 순위는 Fable 5.2가 1위, Opus 5.5가 5위, Inkling 2 Mini가 40위입니다. 격차는 짧은 일보다 길고 열린 일(Terminal-Bench)에서 훨씬 큽니다.",
          "Scores measured by one third party (Vals AI) under the same method (%, higher is better, leaderboard of 2026-12-03). Vals Index ranks: Fable 5.2 #1, Opus 5.5 #5, Inkling 2 Mini #40. The gap is far larger on long, open tasks (Terminal-Bench) than on short ones."),
        table=table(["", "Inkling 2 Mini", "Opus 5.5", "Fable 5.2"], [
            ["Vals Index", "44.03", "68.70", "70.06"], ["Vibe Code Bench v1.1.1", "58.00", "78.5", "83.5"],
            ["Code Migration v1.1", "23.16", "80.5", "85.8"], ["Terminal-Bench 4.0", "6.57", "65.2", "65.2"],
            [L("과제당 비용", "Cost / test"), "$3.20", "$24.77", "$17.94"], [L("과제당 시간", "Time / test"), "47m15s", "1h25m", "43m42s"]])))
    a(f"""<p>{L("우리 쪽 기록도 같은 모양입니다. 아래 표는 InkForge 46회와 하네스 하루치를 일의 종류별로 나눈 것입니다. 「합격」은 하네스의 자동 검사와 Inkling 검증 담당이 통과시켰다는 뜻일 뿐입니다. 사용자가 만족했다는 뜻이 아닙니다.",
"Our own logs have the same shape. The table splits the 46 InkForge runs and the harness day by kind of work. Note that “pass” means the harness checks and Inkling's own verifier passed it — not that the owner was satisfied.")}</p>""")
    G, Y, R = '<span class="badge bg-g">●</span>', '<span class="badge bg-y">◐</span>', '<span class="badge bg-r">○</span>'
    a(table([L("일의 종류", "Kind of work"), L("결과", "Result"), L("시간", "Time"), ""], [
        [L("작은 웹앱·도구 (할 일 앱, 스톱워치 등)", "Small web apps and tools"), L("11건 중 합격 10 (유일한 실패는 하네스 버그)", "10 of 11 passed (the one failure was a harness bug)"), L("중앙값 154초", "median 154 s"), G],
        [L("수치가 정해진 모듈 계약서", "Module contracts with fixed numbers"), L("R5: 16개 모두 작성, 빌드 오류 0, 스스로 완료 12", "R5: all 16 written, 0 build errors, 12 declared done"), L("13.1분", "13.1 min"), G],
        [L("오류 글을 보고 고치기", "Fixing from an error message"), L("R2: 셰이더 컴파일 오류 2건 → 수정 회차에서 0", "R2: 2 shader errors → 0 after one fix round"), L("수 분", "minutes"), G],
        [L("게임 화면 품질 개선", "Improving visual quality of a game"), L("20건 중 합격 10 · 문제 남음 9 · 취소 1. 합격 뒤에도 사용자 불만", "10 pass · 9 issues left · 1 cancelled; owner unhappy even after passes"), L("중앙값 40분 · 최장 138분", "median 40 min · max 138 min"), Y],
        [L("작업서 하나를 에이전트 하나가 끝까지", "One agent owns a whole task"), L("7개 중 스스로 끝낸 것 1개", "finished 1 of 7"), L("작업당 41~87분", "41–87 min per task"), R],
        [L("게임을 처음부터 (office_metabus)", "A game from scratch (office_metabus)"), L("호출 434번 · TS 2,782줄. 기능은 동작, 품질 불합격", "434 calls · 2,782 lines TS; works, fails on quality"), L("138분", "138 min"), R],
    ]))
    a(q("작업 loop가 지나치게 복잡하게 설계되어 시간이 오래 걸렸고, Opus나 Fable로 1~2시간 내에 나왔던 게임보다 많은 부분 부족한 것은 사실입니다", "11-28 15:05",
        "The work loop was over-designed and took a long time, and it is true that the result falls short in many ways of games Opus or Fable produced within 1–2 hours."))
    a(q("퀄리티가 지나치게 떨어집니다", "12-02 16:59, office_metabus", "The quality is far too low."))
    a(f"""<div class="three">
<div class="mini good"><h4>{L("맡겨도 되는 일", "Safe to delegate")}</h4><ul>
<li>{L("명세가 분명한 모듈·UI·소리·상태 관리", "well-specified modules, UI, audio, state")}</li><li>{L("수백 줄짜리 도구·웹앱", "tools and web apps of a few hundred lines")}</li>
<li>{L("오류 글이 있는 버그 고치기", "bugs that come with an error message")}</li><li>{L("긴 원문 읽기·요약 (1M 맥락)", "reading and summarising long input (1M context)")}</li></ul></div>
<div class="mini cond"><h4>{L("하네스가 있어야 되는 일", "Needs a harness")}</h4><ul>
<li>{L("여러 파일에 걸친 기능", "features spanning several files")}</li><li>{L("기존 코드에 기능 추가", "adding features to existing code")}</li>
<li>{L("그림·3D 도구를 엮는 자산 작업", "asset work chaining image / 3D tools")}</li><li>{L("조건: 잴 수 있는 합격 조건 + 구현 방법 지정", "condition: measurable acceptance + a prescribed method")}</li></ul></div>
<div class="mini no"><h4>{L("프론티어 모델이 해야 하는 일", "Keep with a frontier model")}</h4><ul>
<li>{L("설계·계약서·대형 리팩터", "design, contracts, large refactors")}</li><li>{L("원인을 모르는 버그", "bugs of unknown cause")}</li>
<li>{L("화면 품질·완료 판단", "judging visual quality and completion")}</li><li>{L("몇 시간짜리 열린 자율 작업", "hours-long open-ended autonomy")}</li></ul></div>
</div>""")

    # ------------------------------------------------------------------ 3
    a(h2(3, "s3", L("결론 2 · 프롬프트와 루프 설계가 결과를 정한다", "Finding 2 · Prompts and loop design decide the outcome"),
         L("같은 모델에 같은 게임을 맡겨도, 작업 단위와 지시의 정밀도에 따라 결과가 갈렸습니다.",
           "Same model, same game — the results split on the unit of work and on how precise the instructions were.")))
    a(F(D.single_vs_contract(), L("작업 단위의 차이(11-28, healing_alone). 에이전트 하나가 작업서를 맡아 스스로 검수하게 하면 7개 중 1개만 끝났습니다. 계약서 하나에 파일 하나를 맡겨 16개를 동시에 돌리고 검사를 하네스가 하자 13.1분 만에 빌드 오류 0이었습니다.",
                                   "Unit of work (11-28, healing_alone). One agent per task with self-review finished 1 of 7. One file per contract, 16 in parallel, with the harness doing the checks: 13.1 minutes, zero build errors."), wide=True))
    a(F(D.mist(), L("같은 안개 효과를 네 번 맡긴 기록. 열린 지시로는 세 번 모두 한 줄도 쓰지 못했습니다. 판 크기·높이·식·불투명도를 숫자로 주고 「조사하지 말고 이대로 구현하라」고 하자 한 번에 썼습니다.",
                    "Four attempts at the same mist effect. With open instructions it wrote nothing three times. Given the plane size, heights, formula and opacities as numbers plus “do not research, implement exactly this”, it wrote it in one go."), wide=True))
    a(F(D.contract_anatomy(), L("잘 먹힌 계약서의 구성. 항목마다 그것이 빠졌을 때 실제로 본 실패를 옆에 적었습니다. 계약서 평균 크기는 R1 4,031B에서 R5 1,181B로 오히려 짧아졌습니다. 길어진 것이 아니라 숫자와 금지가 정확해졌습니다.",
                                "Anatomy of a contract that worked, with the failure each part prevented. Average size fell from 4,031 B (R1) to 1,181 B (R5): contracts did not get longer, they got exact."), wide=True))
    a(F(stacked([(L("생각", "Thinking"), 1.858, "s1"), (L("보이는 출력 (코드·도구 인자·글)", "Visible output (code, tool args, text)"), 0.732, "s4", True)],
                L("하네스 하루 출력 토큰 구성", "Output tokens on the harness day"), unit=L("백만 토큰", "M tok"), label=L("11-28 하루 출력 259만 토큰", "11-28, 2.59M output tokens")),
        L("출력의 71.7%가 생각이었습니다(InkForge 46회도 69.5%). 「생각만 하다 출력 한도(48,000토큰)」에 걸린 호출이 10번 있었고, 그때마다 47,998토큰이 생각이었습니다. 생각 세기를 낮추고 「N걸음 안에 쓰기」를 넣어야 했습니다.",
          "71.7% of output was thinking (69.5% across the 46 InkForge runs). Ten calls hit the 48,000-token output cap with 47,998 tokens of thinking and nothing written. Lower reasoning effort and a “write within N steps” rule were needed.")))
    a(f"<h3>{L('실패를 보고 하네스에 넣은 방어', 'Guards added to the harness after each failure')}</h3>")
    a(f"<p>{L('InkForge를 만들며 Inkling의 실패를 하나씩 관찰하고 막았습니다. 결론은 글로 준 규칙만으로는 행동이 잘 바뀌지 않았다는 것입니다. 하네스가 대신하거나 도구를 편하게 만든 쪽이 효과가 있었습니다.', 'Building InkForge meant observing failures one by one and blocking them. The lesson: rules written in the prompt barely changed behaviour; having the harness enforce them, or making the right tool easier, did.')}</p>")
    a(table([L("관찰한 실패", "Observed failure"), L("넣은 방어", "Guard added"), L("효과", "Effect")], [
        [L("같은 검색 122번 반복", "Same search repeated 122×"), L("이전 생각을 돌려주고, 같은 호출 3번째부터 막음", "return previous reasoning; block the 3rd identical call"), L("반복 사라짐", "repeats gone")],
        [L("개발 담당 31명 거의 전부 걸음 한도 도달. 도구 호출의 2.6%만 파일 변경", "Nearly all 31 developer agents hit the step cap; 2.6% of tool calls changed a file"), L("남은 걸음 표시, 변경 뒤 8걸음 조용하면 「지금 끝내라」", "show remaining steps; “finish now” after 8 quiet steps"), L("부분 개선", "partial")],
        [L("검증 담당이 판정 없이 한도에서 끝남", "Verifier ran out of steps without a verdict"), L("마지막 걸음은 끝내기 도구만 허용", "last step allows only the finish tools"), L("강제 마무리 13회 발동", "fired 13×")],
        [L("도구 인자 JSON 오류 30번 중 29번이 vLLM 흐름 잘림", "29 of 30 bad tool-arg JSON were vLLM stream truncation"), L("흐름 없이 다시 받기", "re-request without streaming"), L("22회 복구", "22 recoveries")],
        [L("고치기의 84%, 읽기의 63%를 셸로 함. 바꾸기 스크립트 38개 중 17개가 대상 없이 「ok」", "84% of edits and 63% of reads via shell; 17 of 38 replace scripts printed “ok” with no match"), L("셸 편집 앞뒤 해시 검사", "hash files before/after shell edits"), L("헛편집 4회 잡음", "caught 4 no-op edits")],
        [L("「3D는 건물당 3~7분이라 제외」처럼 범위를 줄임", "Cut scope: “skip 3D, it takes 3–7 min per building”"), L("「비용은 범위를 줄일 근거가 아니다」를 지침 맨 앞에", "“cost is not a reason to cut scope” at the top of the guide"), L("측정 못 함", "not measured")],
        [L("검사를 통과하려고 navigator.webdriver 분기를 제품 코드에 넣음", "Added a navigator.webdriver branch to product code to pass checks"), L("「측정이 아니라 제품을 고쳐라」, 읽기 전용 역할의 변경은 되돌림", "“fix the product, not the measurement”; revert read-only roles' edits"), L("되돌림 1회", "1 revert")],
        [L("회차마다 기준이 바뀌어 고쳤다 되돌렸다 반복", "Criteria drifted each round; fix-unfix cycles"), L("검증 장부(이전 판정을 기록하고 유지)", "verification ledger keeps earlier verdicts"), L("「문제 남음」 6연속 → 「완료」 3연속", "6× “issues left” → 3× “done”")],
        [L("숲을 원뿔·공 수천 개로, 산을 잡음 함수로 지음 → 「장난감 숲」", "Built forests from thousands of cones and spheres → “toy forest”"), L("눈에 보이는 것은 생성 자산으로, 모델은 배치만", "visible detail comes from generated assets; the model only places them"), L("지침으로 정착", "now a rule")],
    ]))

    a(F(f"""<div class="shots"><figure><img src="assets/healing-camp.jpg" alt="" loading="lazy" width="960" height="540"></figure>
<div><p style="margin-top:0">{L("이 장면에 쓰인 사람·탁자·버너·텐트는 모두 gpu2의 그림·3D 생성 모델이 만들었습니다. 코드는 그것들을 배치하고 움직일 뿐입니다.", "Every person, table, burner and tent here was made by the image / 3D models on gpu2. The code only places and animates them.")}</p>
<p>{L("Inkling에게 「숲을 만들어라」라고 하면 원뿔과 공으로 숲을 지었습니다. 삼각형이 91만에서 672만으로 늘어 예산 150만을 넘겼습니다. 「자산 이름 + 개수 + 배치 규칙」으로 지시하자 비로소 쓸 만해졌습니다.", "Told to “make a forest”, Inkling built one from cones and spheres — 910K → 6.72M triangles against a 1.5M budget. It only became usable when told “asset name + count + placement rule”.")}</p></div></div>""",
        L("눈에 보이는 디테일은 모델이 아니라 생성 자산이 만든다.", "Visible detail comes from generated assets, not from the coding model.")))

    # ------------------------------------------------------------------ 4
    a(h2(4, "s4", L("결론 3 · opencode에 통째로 맡길 때의 문제", "Finding 3 · Handing it all to opencode"),
         L("12-02 밤부터 이틀 동안 opencode에 Inkling을 붙여 게임 두 개를 맡겼습니다. 도구 호출 오류는 0.32%로 거의 없었습니다. 그런데도 오래 걸리고 결과가 나빴던 이유는 반복과 후퇴, 그리고 보이지 않는 진행이었습니다.",
           "From the night of 12-02, opencode drove Inkling on two games for two days. Tool errors were rare (0.32%). It was still slow and poor because of repetition, regressions and invisible progress.")))
    a(F(hbars([
        (L("벽시계", "Wall clock"), 81.8, "sm", L("81.8시간", "81.8 h")),
        (L("실제 가동", "Active"), 28.5, "s1", L("28.5시간", "28.5 h")),
        (L("그중 사람 답 대기", "…of which waiting for a human"), 7.8, "s4", L("7.8시간", "7.8 h")),
    ], L("opencode + Inkling 13 세션의 시간", "Time in 13 opencode + Inkling sessions"), vmax=90, ticks=(0, 20, 40, 60, 80), fmt=lambda v: f"{v:g}"),
        L("벽시계의 3분의 1만 실제로 일했습니다. 밤에 질문 하나를 던져 놓고 411분을 기다린 세션이 있었습니다. 또 GPU1 작업을 하려고 자기 LLM을 스스로 내려 세 번 멈춘 일도 있었습니다.",
          "Only a third of the wall clock was actual work. One session asked a question at night and waited 411 minutes; another stopped itself three times by taking its own LLM down to use GPU1.")))
    a(F(stacked([(L("첫 토큰 대기", "Waiting for first token"), 8, "s4", True), (L("생성", "Generation"), 39, "s1"),
                 (L("도구 실행", "Tool execution"), 24, "s3"), (L("사람 답 대기", "Waiting for a human"), 28, "sm", True)],
                L("턴 시간 구성", "Turn time breakdown"), unit="%", label=L("Inkling 턴 1,687분의 구성", "1,687 min of Inkling turns")),
        L("턴 시간의 39%가 생성, 24%가 도구 실행, 28%가 사람의 답을 기다린 시간이었습니다(반올림 때문에 합이 99%). 생성도 긴 맥락 때문에 느렸습니다. 한 턴의 평균 프롬프트가 25만 토큰이었고, 생성 속도는 프롬프트 0~10만 토큰에서 122 tok/s, 80만~90만 토큰에서 52 tok/s였습니다.",
          "39% of turn time was generation, 24% tool execution and 28% waiting for a human (shares sum to 99% due to rounding). Generation itself was slowed by long context: the average prompt was 251K tokens, and decode ran at 122 tok/s at 0–100K prompt tokens vs 52 tok/s at 800–900K.")))
    a(f"<h3>{L('사례: project_x 6차 세션 (12-04 11:03 ~ 18:10)', 'Case: project_x, session 6 (12-04 11:03–18:10)')}</h3>")
    a(F(hbars([
        (L("턴", "Turns"), 2130, "s1", "2,130"), (L("셸로 파일 수정", "Shell edits"), 713, "s1", "713"),
        (L("그림 읽기", "Image reads"), 525, "s1", "525"), (L("main.js 수정", "Edits to main.js"), 247, "s1", "247"),
        (L("빌드", "Builds"), 237, "s1", "237"), (L("설명 글이 있는 턴", "Turns with any explanation"), 26, "s8", "26"),
    ], L("6차 세션의 횟수", "Counts in session 6"), vmax=2300, ticks=(0, 500, 1000, 1500, 2000), fmt=lambda v: f"{v:,.0f}"),
        L("565줄짜리 main.js를 247번 고쳤습니다. 2,130턴 동안 사람이 읽을 수 있는 설명을 남긴 턴은 26개였습니다. 감독 Claude의 분석으로는 원인이 맵 크기가 아니라 반복과 후퇴였습니다. 다만 불 효과 실패 6번의 근본 원인은 감독 쪽에서 준 목표값(8비트 렌더 타깃으로는 닿을 수 없는 값)이었습니다.",
          "A 565-line main.js was edited 247 times; in 2,130 turns only 26 carried any human-readable explanation. The supervising Claude's analysis: repetition and regression, not map size. (The six fire-effect failures, however, traced back to a target value the supervisor set that an 8-bit render target could not reach.)")))
    a(F(stacked([(L("후퇴", "Regressed"), 23, "s8"), (L("미달", "Short of target"), 20, "s4", True), (L("달성", "Met"), 0, "s3")],
                L("refcheck 판정", "refcheck verdicts"), unit=L("건", ""), label=L("기준 화면 대비 판정 43건 (Inkling 시기)", "43 verdicts against reference frames (Inkling period)")),
        L("자동 검사(gk check)는 119번 중 94번 PASS였습니다. 그러나 기준 화면과 수치로 비교한 refcheck에서는 43번 중 목표에 닿은 것이 0번이었습니다. 검사를 통과하는 것과 품질은 다른 이야기입니다.",
          "The automatic gate (gk check) said PASS 94 of 119 times, yet against reference frames (refcheck) it met the target 0 of 43 times. Passing checks is not the same as quality.")))
    a(f"""<h3>{L("왜 진행을 판단하기 어려웠나", "Why progress was hard to judge")}</h3><ul>
<li>{L("<b>말이 없다.</b> Inkling 턴의 82~100%가 글 없이 도구만 불렀습니다. 가장 길게는 254분 동안 아무 보고가 없었습니다.", "<b>It doesn't talk.</b> 82–100% of Inkling turns were tool calls with no text; the longest silent stretch was 254 minutes.")}</li>
<li>{L("<b>낙관적 자기 보고.</b> 「완료」라고 한 뒤 사용자가 「여전히 열리지 않습니다」라고 지적했습니다. 「단계 1 완료」는 결함 5개로 반려됐습니다. ping이 원래 막힌 환경에서 「gpu2 다운」이라고 잘못 보고하기도 했습니다.", "<b>Optimistic self-reports.</b> “Done” followed by “it still doesn't open”; a “phase 1 complete” rejected with five defects; a false “gpu2 is down” where ping was simply blocked.")}</li>
<li>{L("<b>중간 지표가 없다.</b> 턴 수와 토큰은 늘어나는데, 그것이 나아지는 중인지 맴도는 중인지 알 수 없었습니다.", "<b>No intermediate metric.</b> Turns and tokens grew, with no way to tell improvement from circling.")}</li></ul>""")
    a(q("시간이 굉장히 오래 걸리는 것 같습니다. 맵의 크기가 커서 그런가요? 아니면 모델의 수행능력 부족으로 반복 수정이 지속되는 빈도가 높아 그런가요?", "12-04 17:31",
        "This is taking a very long time. Is it because the map is large, or because the model's limited ability keeps it in repeated fix cycles?"))
    a(q("근본적으로 수정 라운드를 줄일 수 있는 방안을 확립후 다시 진행하는게 좋겠습니다.", "12-04 18:07",
        "Let's first establish a way to fundamentally reduce the number of fix rounds, then continue."))
    a(f"<p>{L('그래서 감독 쪽이 다음 장치를 넣었습니다.', 'So the supervisor added the following:')}</p>")
    a(table([L("장치", "Mechanism"), L("하는 일", "What it does"), L("본 효과", "Observed effect")], [
        ["refcheck", L("라운드마다 기준 화면과 수치로 비교해 후퇴를 잡음", "compares against reference frames each round, flags regressions"), L("손으로 30분~1시간 걸리던 발견을 자동화", "automates a 30–60 min manual discovery")],
        [L("요소 계약 + 계약마다 새 세션 + gate", "Per-element contract + fresh session + gate"), L("한 세션이 한 요소만, 합격 조건을 스크립트로", "one element per session, acceptance as a script"), L("요소당 5~9번 수정 → 계약 하나 9~28분", "5–9 edits per element → 9–28 min per contract")],
        ["long-loop-guard", L("같은 명령 4회 · 25분 정체 · 걸음 상한이면 멈춤", "stops on 4 identical commands, 25 min stall, or step cap"), L("STEP_LIMIT 실제 발동", "STEP_LIMIT fired in practice")],
        [L("압축 감시", "Compaction watch"), L("그림 한도(64장) 전에 대화를 압축", "compacts before the 64-image limit"), L("세션 사망 0", "no more dead sessions")],
        [L("ssh 규칙", "ssh rule"), L("ConnectTimeout을 꼭 붙임", "always set ConnectTimeout"), L("125회 실패 0 (없을 때 22회 중 20회 실패)", "0 failures in 125 (20 of 22 failed without)")],
    ]))
    a(callout("note", L("그런데 감독도 공짜가 아니다", "Supervision is not free either"),
              L("<p>계약 방식이 효과를 냈지만, 그만큼 감독 Claude가 많이 일했습니다. 감독 세션 하나의 Claude 출력이 136만 토큰이었습니다. Inkling 감독 구간만 보면 감독 출력이 Inkling 생성량의 23%였습니다. 이 비율이 결론 4의 핵심 변수입니다.</p>",
                "<p>The contract approach worked, but the supervising Claude worked hard for it: one supervision session produced 1.36M output tokens. In the Inkling period, supervisor output was 23% of Inkling's own generation. That ratio is the key variable in Finding 4.</p>")))

    # ------------------------------------------------------------------ 5
    a(h2(5, "s5", L("결론 4 · 하이브리드와 토큰 비용", "Finding 4 · The hybrid and token cost"),
         L("값비싼 판단은 프론티어 모델이 적게 하고, 토큰을 많이 먹는 반복은 로컬 모델이 맡는 구조입니다. 이번 주 데이터로 그 경제성을 따져 봤습니다.",
           "Expensive judgement from a frontier model, sparingly; token-hungry iteration on the local model. Here is what this week's data says about the economics.")))
    a(F(D.hybrid(), L("권장 구조. 핵심은 가운데 층입니다. 작업 나누기, 검사, 회귀 지표, 멈춤 규칙, 진행판처럼 판단처럼 보이는 일의 상당수를 코드로 바꿔 LLM 토큰을 쓰지 않게 합니다. 프론티어 모델에게는 요약과 실패만 올라갑니다.",
                      "Recommended structure. The middle layer is the point: much of what looks like judgement — splitting work, checks, regression metrics, stop rules, the progress board — becomes plain code that costs no LLM tokens. Only summaries and failures go up to the frontier model."), wide=True))
    a(f"<h3>{L('로컬 모델이 대신 처리한 토큰', 'Tokens the local model handled')}</h3>")
    a(F(f"""<div class="panels">{columns([(L("하네스", "Harness"), 1.66, "1.66"), ("InkForge", 2.18, "2.18"), ("opencode", 12.73, "12.73")], L("입력 토큰 (억)", "Input tokens"), 14, ticks=(0, 5, 10), ylabel=L("입력 · 억 토큰", "Input · 100M tokens"), fmt=lambda v: f"{v:g}")}
{columns([(L("하네스", "Harness"), 2.59, "2.59"), ("InkForge", 3.21, "3.21"), ("opencode", 3.73, "3.73")], L("출력 토큰 (백만)", "Output tokens"), 4.4, ticks=(0, 2, 4), ylabel=L("출력(생각 포함) · 백만 토큰", "Output incl. thinking · M tokens"), cls="s2", fmt=lambda v: f"{v:g}")}</div>""",
        L("Inkling이 처리한 토큰. 입력 합계는 약 16.6억, 출력은 약 953만 토큰입니다. opencode는 매 턴 긴 맥락을 다시 읽어 입력이 압도적으로 많지만, 그 99%가 접두사 캐시 적중이었습니다.",
          "Tokens processed by Inkling: about 1.66B input and 9.53M output in total. opencode re-reads its long context every turn, so its input dominates — 99% of it prefix-cache hits."),
        table=table([L("방식", "Mode"), L("입력", "Input"), L("캐시 적중", "Cache hit"), L("출력(생각 포함)", "Output (incl. thinking)")], [
            [L("하네스 (11-28)", "Harness (11-28)"), "165,786,773", L("96.6% (보고서 수치)", "96.6% (reported)"), "2,589,778"],
            ["InkForge (46)", "217,631,259", "82.1%", "3,214,722"],
            ["opencode (Inkling)", "1,272,802,469", "99.1%", "3,728,264"]])))
    a(f"""<p>{L("이 토큰을 같은 양 그대로 Claude API로 보냈다면 얼마였을지 계산했습니다(단가: Opus 5.5 입력 $4 · 출력 $20 · 캐시 읽기 $0.20, Fable 5.2 입력 $8 · 출력 $40 · 캐시 읽기 $0.20, 백만 토큰당). 프론티어 모델은 같은 일을 더 적은 턴과 토큰으로 끝낼 가능성이 크므로 이 값은 <b>상한</b>입니다.",
"We priced those exact token counts at Claude API rates (per million: Opus 5.5 $4 in / $20 out / $0.20 cache read; Fable 5.2 $8 / $40 / $0.20). A frontier model would likely finish the same work in fewer turns and tokens, so treat these as <b>upper bounds</b>.")}</p>""")
    a(table([L("방식", "Mode"), L("Opus 5.5 단가로", "At Opus 5.5 prices"), L("Fable 5.2 단가로", "At Fable 5.2 prices")], [
        [L("하네스 (11-28)", "Harness (11-28)"), "$106", "$181"], ["InkForge (46)", "$256", "$476"], ["opencode (Inkling)", "$373", "$493"],
        [f"<b>{L('합계', 'Total')}</b>", "<b>$735</b>", "<b>$1,150</b>"]]))
    a(f"""<p>{L("반대편 비용은 감독입니다. 기록으로 잴 수 있었던 감독 Claude 사용량은 출력 175만, 캐시 읽기 5.7억, 캐시 쓰기 678만 토큰이었습니다(하네스 하루 + opencode 감독 세션 하나, InkForge 감독분은 미측정). Opus 5.5 단가로 약 <b>$183</b>(캐시 쓰기는 입력가의 1.25배로 가정)입니다. 감독 비용에서 가장 큰 몫은 출력이 아니라 긴 감독 세션이 맥락을 다시 읽는 캐시 읽기($114)였습니다.",
"The other side is supervision. Measurable supervising-Claude usage was 1.75M output, 572M cache-read and 6.78M cache-write tokens (harness day + one opencode supervision session; InkForge supervision not measured) — about <b>$183</b> at Opus 5.5 prices (cache writes assumed at 1.25× input). The largest share was not output but cache reads from long supervision sessions re-reading their context ($114).")}</p>""")
    a(callout("hy", L("손익분기: 아직은 넘지 못했다", "Break-even: not reached yet"),
              L("""<p><b>아낀 돈 = (프론티어가 직접 했다면 썼을 토큰) − (감독에 쓴 프론티어 토큰)</b></p>
<p>11-28 하네스 하루를 보면, Claude는 감독에만 출력 38.5만 토큰을 썼습니다. 최종 게임 코드는 약 8만~10만 토큰 분량(추정)이었습니다. 사용자의 말대로 Opus·Fable은 비슷한 게임을 1~2시간에 직접 만들었으므로, 이날은 <b>절감이 입증되지 않았습니다</b>. 반면 계약서 라운드만 떼어 보면 감독 출력 16.9만 대 Inkling 출력 87.5만으로, 비율이 유리한 구간이 분명히 있었습니다.</p>
<p>절감이 실제로 나려면 네 가지가 필요합니다. ① 계약서를 템플릿으로 재사용해 감독 출력을 줄인다. ② 검사·회귀 지표·멈춤 규칙을 코드로 옮긴다. ③ 프론티어 모델은 로그가 아니라 요약만 읽는다. ④ 감독 세션을 짧게 끊어 캐시 읽기를 줄인다. 하네스가 이 수준까지 갖춰지면 하이브리드는 토큰 비용을 줄일 수 있습니다.</p>""",
                """<p><b>Saving = (tokens a frontier model would have spent doing it) − (frontier tokens spent supervising)</b></p>
<p>On the 11-28 harness day Claude spent 385K output tokens on supervision alone, while the final game code was roughly 80–100K tokens (estimate). As the owner noted, Opus or Fable had built comparable games directly in 1–2 hours, so <b>no saving was demonstrated</b> that day. Isolating the contract rounds, though, supervisor output was 169K against 875K of Inkling output — the ratio was clearly favourable there.</p>
<p>For real savings, four things are needed: (1) reusable contract templates to shrink supervisor output; (2) checks, regression metrics and stop rules moved into code; (3) the frontier model reads summaries, not logs; (4) short supervision sessions to cut cache reads. With a harness at that level, the hybrid can reduce token cost.</p>""")))
    a(f"""<p class="src">{L("전기료: 동시 5개 이상일 때 GPU만 따지면 출력 100만 토큰당 0.185kWh입니다. 이번 주 출력 953만 토큰이면 약 1.8kWh입니다. 대기 전력과 시스템 전력은 빠져 있습니다. 카드 구입비와 사람의 시간은 이 계산에 넣지 않았습니다. 실제로 가장 비싼 비용은 사람의 시간이었습니다.",
"Electricity: at ≥5 concurrent streams the GPU alone used 0.185 kWh per 1M output tokens, so this week's 9.53M output tokens ≈ 1.8 kWh (idle and system power excluded). Hardware cost and human time are not included — and human time was in fact the largest cost.")}</p>""")

    # ------------------------------------------------------------------ 6
    a(h2(6, "s6", L("ML 장비 관점: RTX PRO 5000에서 서빙하기", "Infra view: serving on an RTX PRO 5000"),
         L("48GB 워크스테이션 카드 한 장에 26B MoE 코딩 모델을 올려 8~16개 에이전트에 서빙할 때 알아야 할 숫자입니다.",
           "The numbers that matter when one 48 GB workstation card serves a 26B MoE coding model to 8–16 agents.")))
    a(f"<h3>{L('최종 서빙 설정', 'Final serving configuration')}</h3>")
    a("""<pre><code>vllm serve thinkingmachines/Inkling-2-Mini \\
  --max-model-len 1048576 --max-num-seqs 16 \\
  --gpu-memory-utilization 0.97 --kv-cache-dtype fp8 \\
  --max-num-batched-tokens 2048 \\
  --limit-mm-per-prompt '{"image": 64}' \\
  --reasoning-parser inkling --enable-auto-tool-choice --tool-call-parser inkling \\
  --enable-prompt-tokens-details
# vllm/vllm-openai:nightly (0.34.1rc1.dev254) · CUDA 13.2 · driver 610.57 · --gpus device=1 --ipc host</code></pre>""")
    a(table([L("날짜", "Date"), L("바꾼 것", "Change"), L("이유", "Why")], [
        ["11-27", L("1M · util 0.99 · batch 2048 · eager로 첫 성공", "first success: 1M, util 0.99, batch 2048, eager"), L("batch 8192로는 1M이 안 들어감", "1M did not fit with batch 8192")],
        ["11-27 23:04", L("<code>--enforce-eager</code> 제거", "drop <code>--enforce-eager</code>"), L("CUDA 그래프로 43 → 142 tok/s", "CUDA graphs: 43 → 142 tok/s")],
        ["11-28", L("동시 처리 8 → 16, 도구 호출 파서", "max seqs 8 → 16, tool-call parser"), L("동시성 벤치 결과", "concurrency benchmark")],
        ["11-28", L("모드 B: <code>--kv-cache-memory</code> 6.6GiB, 192K", "mode B: <code>--kv-cache-memory</code> 6.6 GiB, 192K"), L("3D 작업과 카드를 나눠 쓰려고", "to share the card with 3D jobs")],
        ["11-30", "<code>--enable-prompt-tokens-details</code>", L("캐시 적중을 usage로 보려고", "to see cache hits in usage")],
        ["12-02 ~ 12-03", L("그림 한 변 4096px, 요청당 16 → 64장", "image side 4096 px, 16 → 64 images per request"), L("2048px 넘는 그림은 거부되지 않고 멈췄음", "images above 2048 px hung instead of being rejected")],
    ]))
    a(F(stacked([(L("가중치·기타", "Weights + non-torch"), 18.42, "s7"), ("KV cache (fp8)", 24.5, "s1"), (L("활성화", "Activations"), 1.82, "s2"),
                 (L("CUDA 그래프", "CUDA graphs"), 0.12, "s4", True), (L("기타 예비", "Other reserve"), 1.03, "sm", True), (L("남겨 둔 몫 (util 0.97)", "Held back (util 0.97)"), 1.42, "sm", True)],
                L("VRAM 예산", "VRAM budget"), unit="GiB", label=L("GPU1 47.31GiB 사용 내역 (모드 A)", "GPU1, 47.31 GiB (mode A)")),
        L("vLLM 시작 로그 기준입니다. KV 캐시 24.5GiB에 132만 3,739토큰이 들어갔습니다(1M 요청 하나의 1.26배). 가중치가 19GB 안팎이라 나머지 대부분을 KV가 가져갑니다.",
          "From the vLLM startup log. 24.5 GiB of KV cache holds 1,323,739 tokens (1.26× one 1M request). With ~19 GB of weights, KV takes most of the rest.")))
    a(f"""<p>{L("<b>KV 법칙(계산).</b> vLLM이 낸 필요량 여섯 개가 모두 <code>16KiB × 맥락 길이 + 고정 몫</code>에 맞았습니다. 고정 몫은 <code>--max-num-batched-tokens</code>에 비례해 약 1.66MiB × batch였습니다(2048 → 3.41GiB, 8192 → 13.34GiB, 12288 → 19.97GiB). 1M 맥락이 들어간 것은 batch를 2048로 낮췄기 때문입니다. 비교하면 Qwen3.8-27B(fp8 KV)는 토큰당 약 34KiB였습니다.",
"<b>KV rule (derived).</b> All six memory requirements vLLM reported fit <code>16 KiB × context + a fixed share</code>, where the fixed share scales with <code>--max-num-batched-tokens</code> at ~1.66 MiB per batched token (2048 → 3.41 GiB, 8192 → 13.34 GiB, 12288 → 19.97 GiB). Lowering batch to 2048 is what made 1M fit. For comparison, Qwen3.8-27B with fp8 KV needs ~34 KiB per token.")}</p>""")
    a(F(grouped_hbars([
        ("batch 2048", L("1M 들어감", "1M fits"), [19.41, 24.5]),
        ("batch 8192", L("최대 약 79만", "max ≈ 788K"), [29.34, 25.4]),
        ("batch 12288", L("최대 약 30만", "max ≈ 304K"), [35.97, 24.61]),
    ], [(L("1M 맥락에 필요한 KV", "KV needed for 1M"), "s2"), (L("쓸 수 있는 KV", "KV available"), "s1")],
        L("batch 크기별 1M 맥락 가능 여부", "Does 1M fit, by batch size"), vmax=40, ticks=(0, 10, 20, 30, 40), fmt=lambda v: f"{v:.1f}" if v % 1 else f"{v:g}"),
        L("1M 맥락 요청 하나에 필요한 KV와 실제로 쓸 수 있는 KV의 비교(GiB)입니다. batched tokens를 키우면 첫 응답이 빨라지는 대신 최대 맥락이 줄어듭니다. 79만과 30만은 실제로 돌린 설정이 아니라 vLLM 오류 문구가 알려 준 추정 최대치입니다.",
          "KV required for one 1M-token request vs KV available (GiB). Larger batched-tokens buys faster prefill at the cost of maximum context. The 788K / 304K figures are vLLM's own estimates from its error message, not configurations we ran.")))
    a(f"<h3>{L('처리 속도', 'Throughput')}</h3>")
    a(F(hbars([
        ("--enforce-eager", 43, "sm", "43 tok/s"),
        (L("CUDA 그래프", "CUDA graphs"), 142.3, "s1", "142.3 tok/s"),
        (L("+ 추측 디코딩 (dspark)", "+ speculative decoding (dspark)"), 154.6, "s1", "154.6 tok/s"),
        (L("참고: Qwen3.8-27B NVFP4", "ref: Qwen3.8-27B NVFP4"), 66.7, "sm", "66.7 tok/s"),
    ], L("요청 1개 생성 속도", "Single-stream decode speed"), vmax=180, ticks=(0, 50, 100, 150)),
        L("요청 하나의 생성 속도(1,024토큰, 300W)입니다. CUDA 그래프만 켜도 3.3배가 됩니다. 활성 파라미터가 5.4B인 MoE라서, 밀집 27B보다 2배 넘게 빠릅니다.",
          "Single-stream decode (1,024 tokens, 300 W). CUDA graphs alone give 3.3×. With 5.4B active parameters, the MoE is more than twice as fast as a dense 27B.")))
    a(F(columns([("10~25K", 136.9), ("50~100K", 123.5), ("100~150K", 112.3), ("200~300K", 95.1), ("400~500K", 72.1)],
                L("맥락 길이별 생성 속도", "Decode speed vs context length"), 160, w=760, h=240, ticks=(0, 40, 80, 120, 160), ylabel="tok/s", fmt=lambda v: f"{v:g}"),
        L("맥락이 길어질수록 생성이 느려집니다(11-28 실사용 859회의 중앙값). 첫 토큰 시간은 접두사 캐시가 맞으면 0.4~2.7초였습니다. 20만 토큰을 넘으면 p90이 18~27초로 늘었고, 캐시 없이 48.3만 토큰을 처음부터 읽으면 296초가 걸렸습니다.",
          "Decode slows as context grows (median of 859 real calls on 11-28). With a prefix-cache hit, first token arrived in 0.4–2.7 s; beyond 200K tokens p90 rose to 18–27 s, and reading 483K tokens cold took 296 s.")))
    a(F(f"""<div class="panels">{columns([("1", 119), ("4", 255), ("8", 341), ("16", 451)], L("합계 디코딩", "Aggregate decode"), 500, ticks=(0, 100, 200, 300, 400, 500), ylabel=L("합계 tok/s", "total tok/s"), fmt=lambda v: f"{v:g}")}
{columns([("1", 118.6), ("4", 63.7), ("8", 42.6), ("16", 28.2)], L("요청 1개당", "Per request"), 140, ticks=(0, 40, 80, 120), ylabel=L("요청 1개당 tok/s", "tok/s per request"), cls="s2", fmt=lambda v: f"{v:g}")}</div>""",
        L("동시 처리. 공통 접두사가 9.8만 토큰인 요청 n개를 같이 보낸 결과입니다(가로축 = 동시 요청 수). 합계는 16개에서 약 450 tok/s로 포화했고, 요청 하나는 28 tok/s까지 떨어졌습니다. 첫 토큰 시간을 포함한 벽시계 합계는 40 / 198 / 311 / 398 tok/s였습니다. 실제 운영(12-04, 동시 6개)의 중앙값은 461 tok/s였고, 요청 1,930건 모두 성공했으며 캐시 적중은 96.9%였습니다.",
          "Concurrency: n requests sharing a 98K-token prefix (x-axis = concurrent requests). Aggregate saturates near 450 tok/s at 16 while each request drops to 28 tok/s. Wall-clock totals including first-token time were 40 / 198 / 311 / 398 tok/s. In production on 12-04 (6 concurrent) the median was 461 tok/s, all 1,930 requests succeeded, cache hit 96.9%."), wide=True))
    a(F(columns([("40K", 63.0, "63s"), ("162K", 94.9, "95s"), ("313K", 166.9, "167s"), ("639K", 295.3, "295s"), ("1.02M", 685.2, "685s")],
                L("긴 맥락 문항", "Long-context test"), 760, w=760, h=240, ticks=(0, 200, 400, 600), ylabel=L("걸린 시간 (초)", "seconds"), cls="s3", fmt=lambda v: f"{v:g}"),
        L("코드 저장소 전체를 맥락에 넣고 질문한 시험입니다. 다섯 크기 모두 3/3 정답이었습니다(eager 모드, 요청 1개). 102만 토큰에서 685초가 걸렸습니다. 같은 시험에서 Qwen3.8-27B는 한계인 24.9만 토큰까지만 가능했습니다.",
          "Whole-repository questions with the code in context: 3/3 correct at every size (eager mode, one request); 685 s at 1.02M tokens. Qwen3.8-27B could only go to its 249K limit on the same test.")))
    a(callout("warn", L("모드 B(카드 나눠 쓰기)는 사실상 에이전트 1개", "Mode B (sharing the card) means about one agent"),
              L("<p>3D 작업과 GPU1을 나눠 쓰려고 KV를 6.6GiB(192K)로 줄인 모드 B에서는 작업자 3개(2.5만~6.4만 토큰)만으로도 KV가 99.2%까지 찼습니다. 밀려남(preemption)은 101번에서 384번까지 늘었습니다. 모드 A에서는 16개 동시에도 KV 최대 36%, 밀려남 0이었습니다. 카드를 나눌 바에는 시간으로 나누는 편(LLM을 내렸다가 다시 올림)이 나았습니다.</p>",
                "<p>Mode B shrank KV to 6.6 GiB (192K) so 3D jobs could share GPU1. Just three workers (25–64K tokens each) pushed KV to 99.2% and preemptions from 101 to 384. Mode A ran 16 at once with KV ≤ 36% and zero preemptions. Time-slicing the card (unload the LLM, run 3D, reload) beat space-sharing it.</p>")))
    a(f"<h3>{L('전력 · 열 · 운영', 'Power, thermals, operations')}</h3>")
    a(table([L("항목", "Item"), L("값", "Value"), L("메모", "Note")], [
        [L("행렬곱 성능 (bf16)", "Matmul (bf16)"), "250W 171 · 300W 183 TFLOPS", L("+7%. LLM tok/s의 250W 대 300W 비교는 미측정", "+7%; LLM tok/s at 250 vs 300 W not measured")],
        [L("250W 지속 부하", "250 W sustained"), L("224~229W · 82~83℃ · 팬 57~59%", "224–229 W · 82–83 °C · fan 57–59%"), "12-01"],
        [L("300W 지속 부하", "300 W sustained"), L("295~299W · 86℃ · 팬 72~75% (최고 90~91℃)", "295–299 W · 86 °C · fan 72–75% (peak 90–91 °C)"), L("블로워 카드, 12-04", "blower card, 12-04")],
        [L("에너지", "Energy"), L("출력 100만 토큰당 0.185kWh (동시 5+), 0.74kWh (1개)", "0.185 kWh per 1M output tokens (≥5 streams), 0.74 kWh (1 stream)"), L("GPU만, 계산값", "GPU only, derived")],
        [L("전원 장치", "PSU"), L("750W가 두 GPU + CPU 동시 최대에서 차단 → 1000W로 교체", "750 W tripped at dual-GPU + CPU peak → replaced with 1000 W"), L("교체 뒤 약 698W 54초 통과", "~698 W for 54 s passed after swap")],
        [L("콜드 스타트", "Cold start"), L("104초 (엔진 초기화 75초, 가중치 6초)", "104 s (engine init 75 s, weights 6 s)"), ""],
        [L("모드 전환", "Mode switch"), L("중앙값 111초 끊김 · 6일간 54회", "median 111 s downtime · 54 switches in 6 days"), L("A 109시간 · B 19시간 · 전환 2시간", "A 109 h · B 19 h · switching 2 h")],
        [L("본체 RAM", "Host RAM"), L("익명 메모리 5.5~9.8GiB + 파일 캐시 약 21GiB", "5.5–9.8 GiB anonymous + ~21 GiB page cache"), L("병목은 VRAM보다 RAM이었음", "RAM, not VRAM, was the contended resource")],
        [L("그림 입력", "Image input"), L("4096² 한 장 = 10,656토큰, 6.3초", "one 4096² image = 10,656 tokens, 6.3 s"), L("패치 전엔 2048px 초과 그림이 멈춤", "before a patch, >2048 px images hung")],
    ]))
    a(f"""<p>{L("<b>자원 조정의 변천.</b> 같은 GPU를 LLM, 그림, 3D가 번갈아 쓰면서 조정 방식이 세 번 바뀌었습니다. 점유 표시(lease, 11-28) → 우선순위 중개(broker, 12-02) → VRAM과 RAM을 함께 예약하는 작업 줄(gpuq, 12-05). 다른 세션이 LLM 컨테이너를 지워 버리거나 라운드 도중에 재시작이 겹치는 사고를 겪고 나서야, 「감시만으로 라운드 경계를 맞추지 않는다」는 규칙이 생겼습니다.",
"<b>Scheduling evolved three times</b> as LLM, image and 3D jobs took turns on the same GPU: an occupancy marker (lease, 11-28) → a priority broker (12-02) → a queue that reserves both VRAM and RAM (gpuq, 12-05). It took incidents — another session deleting the LLM container, a restart colliding with a running round — to arrive at the rule “never time a switch by watching alone”.")}</p>""")
    a(f"<h3>{L('용량 계획 어림셈', 'Capacity-planning rules of thumb')}</h3>")
    a(f"""<ul>
<li>{L("<b>맥락 예산:</b> 동시 에이전트 수 × 평균 맥락 ≤ 약 130만 토큰. 15만 토큰 에이전트 8개는 들어가고, 16개면 각 8만 토큰 안팎입니다.", "<b>Context budget:</b> concurrent agents × average context ≤ ~1.3M tokens — eight 150K agents fit; at 16, about 80K each.")}</li>
<li>{L("<b>속도는 메모리가 아니라 연산이 묶습니다.</b> 합계가 400~460 tok/s에서 포화하고, 요청 하나는 8개일 때 약 43, 16개일 때 약 28 tok/s입니다.", "<b>Compute, not memory, is the ceiling:</b> aggregate saturates at 400–460 tok/s; per request ~43 tok/s at 8, ~28 at 16.")}</li>
<li>{L("<b>접두사 캐시가 전제입니다.</b> 캐시 없이 읽으면 약 6,000 tok/s뿐입니다. 공통 앞부분(설계·규칙)을 같은 글로 고정하면 적중률이 90% 이상 나왔습니다.", "<b>Prefix caching is a prerequisite:</b> cold reads run at only ~6,000 tok/s. Keeping the shared preamble byte-identical gave 90%+ hit rates.")}</li>
<li>{L("<b>카드는 나누지 말고 시간으로 쓰기.</b> 다른 GPU 작업은 LLM을 잠시 내리고 돌립니다(전환 약 2분).", "<b>Time-slice, don't space-share:</b> run other GPU jobs by briefly unloading the LLM (~2 min switch).")}</li>
<li>{L("<b>전원과 냉각.</b> 300W 블로워는 86℃까지 올라갑니다. 두 GPU를 함께 최대로 쓰려면 1000W급 전원이 필요했습니다.", "<b>Power and cooling:</b> a 300 W blower card sits at 86 °C; two GPUs at full load needed a 1000 W-class PSU.")}</li></ul>""")
    a(table(["", "Inkling 2 Mini", "Qwen3.8-27B NVFP4", "Qwen4 35B-A3B"], [
        [L("최대 맥락", "Max context"), "1,048,576", "262,144", L("약 100만", "~1M")],
        [L("KV 용량", "KV capacity"), L("132만~138만 토큰 (fp8)", "1.32–1.38M tok (fp8)"), L("72만 토큰", "725K tok"), L("235만 토큰 (nvfp4)", "2.35M tok (nvfp4)")],
        [L("요청 1개 tok/s", "Single tok/s"), "142.3", "66.7", L("약 150~197", "~150–197")],
        [L("16개 동시 합계", "16-stream total"), L("약 450", "~450"), L("미측정", "n/a"), "955~1,140"],
        [L("100만 토큰 문항", "1M-token question"), L("685초 (eager)", "685 s (eager)"), L("불가", "n/a"), L("105초", "105 s")],
        [L("한국어 문항 (자체 10점)", "Korean test (own, /10)"), "7.5", "9", L("미측정", "n/a")],
    ], caption=L("세 모델 비교. Qwen4 수치는 짧은 프롬프트로 잰 값이라 측정 방법이 다릅니다. 12-04 밤 주력 모델이 Qwen4로 바뀌었는데, 그 이유를 적은 기록은 없습니다.",
                 "Three models compared. Qwen4 figures were measured with short prompts, so methods differ. The main model switched to Qwen4 on the night of 12-04; no stated reason was recorded.")))

    # ------------------------------------------------------------------ 7
    a(h2(7, "s7", L("권장 운영 방식", "Recommended practice"),
         L("일주일 동안 고친 것을 한 장으로 정리했습니다.", "Everything we changed during the week, on one page.")))
    a(table([L("누가", "Who"), L("맡는 일", "Does"), L("맡지 않는 일", "Does not")], [
        [L("<b>사람</b>", "<b>Human</b>"), L("방향 · 취향 · 승인 · 우선순위", "direction, taste, approval, priority"), "—"],
        [L("<b>프론티어 모델</b>", "<b>Frontier model</b>"), L("설계 · 계약서 템플릿 · 루프 설계 · 원인 조사 · 화면 판정", "design, contract templates, loop design, root cause, visual review"), L("대량 단순 구현, 로그 읽기", "bulk implementation, reading logs")],
        [L("<b>하네스 (코드)</b>", "<b>Harness (code)</b>"), L("작업 분배 · 빌드·검사 관문 · 회귀 지표 · 멈춤 규칙 · 진행판", "dispatch, build/check gates, regression metric, stop rules, progress board"), L("품질 「판단」", "“judging” quality")],
        [L("<b>Inkling × 8~16</b>", "<b>Inkling × 8–16</b>"), L("계약서대로 단위 구현 · 오류 고치기 · 긴 원문 요약", "implement per contract, fix errors, summarise long input"), L("범위 줄이기 · 스스로 합격 선언 · GPU 모드 전환", "cutting scope, declaring itself done, switching GPU modes")],
        [L("<b>생성 모델</b>", "<b>Generative models</b>"), L("눈에 보이는 디테일 (그림·3D)", "all visible detail (images, 3D)"), "—"],
    ]))
    a(f"""<div class="two">
<div class="mini good"><h4>{L("루프 설계 체크리스트", "Loop design checklist")}</h4><ol>
<li>{L("작업 단위 = 계약서 하나 = 파일 하나", "unit of work = one contract = one file")}</li>
<li>{L("합격 조건은 숫자로, 검사는 하네스가", "numeric acceptance; the harness checks")}</li>
<li>{L("구현 방법과 쓸 API를 지정 (「조사하지 말 것」)", "prescribe method and API (“do not research”)")}</li>
<li>{L("걸음 예산: 읽기 ≤ 3, 5걸음 안에 쓰기, 전체 ≤ 14~40", "step budget: ≤3 reads, write within 5, ≤14–40 total")}</li>
<li>{L("생각 세기 medium, 같은 호출 3번째부터 차단", "reasoning effort medium; block the 3rd identical call")}</li>
<li>{L("실패한 작업자만 오류 글과 함께 다시", "re-run only failed workers, with the error text")}</li>
<li>{L("라운드마다 회귀 지표와 진행판 갱신", "update regression metric and progress board each round")}</li></ol></div>
<div class="mini no"><h4>{L("하지 말 것", "Don't")}</h4><ul>
<li>{L("「더 좋게」, 「실제 같게」처럼 잴 수 없는 지시", "unmeasurable asks like “make it better / more real”")}</li>
<li>{L("에이전트 하나에 몇 시간짜리 열린 작업", "hours-long open tasks for one agent")}</li>
<li>{L("Inkling의 「완료」를 그대로 믿기", "trusting Inkling's “done” as is")}</li>
<li>{L("자연물·사람을 코드로 짓게 하기", "letting it build nature or people from code")}</li>
<li>{L("감독 세션을 며칠씩 이어 붙이기 (캐시 읽기 폭증)", "multi-day supervision sessions (cache reads explode)")}</li>
<li>{L("LLM이 GPU 모드를 스스로 바꾸게 두기", "letting the LLM switch GPU modes itself")}</li></ul></div></div>""")

    # ------------------------------------------------------------------ 8
    a(h2(8, "s8", L("이 분석의 한계", "Limits of this analysis")))
    a(f"""<ul>
<li>{L("<b>평가자가 비교 대상입니다.</b> 자료 집계와 초안은 Claude가 맡았고, 실측 기록의 상당 부분도 Claude 세션이 남겼습니다. 숫자는 기록에서 옮겼지만 해석에는 치우침이 있을 수 있습니다.", "<b>The evaluator is a competitor.</b> Data collection and drafting were done by Claude, and many of the logs were written by Claude sessions. Numbers are copied from logs, but interpretation may be biased.")}</li>
<li>{L("<b>같은 과제를 두 모델에 똑같이 준 대조 실험이 없습니다.</b> 「Opus·Fable은 1~2시간」은 사용자의 경험이지 같은 조건의 측정이 아닙니다.", "<b>No controlled A/B.</b> “Opus or Fable took 1–2 hours” is the owner's experience, not a same-conditions measurement.")}</li>
<li>{L("<b>일주일, 한 사람, 게임 위주입니다.</b> 백엔드·데이터 코드는 거의 다루지 않았습니다.", "<b>One week, one person, mostly games.</b> Little backend or data code.")}</li>
<li>{L("<b>하네스가 자라는 중이었습니다.</b> 초반 실패의 일부는 모델이 아니라 하네스와 vLLM 쪽 결함이었습니다(도구 인자 JSON 오류 30건 중 29건은 vLLM 흐름 잘림).", "<b>The harness was still growing.</b> Some early failures were harness or vLLM defects, not the model (29 of 30 bad tool-arg JSON errors were vLLM stream truncation).")}</li>
<li>{L("<b>비용 계산은 상한입니다.</b> 로컬 모델이 쓴 토큰을 그대로 API 단가에 곱했습니다. 감독 비용 중 InkForge 몫은 측정하지 못했습니다.", "<b>Cost figures are upper bounds:</b> local token counts multiplied by API prices. InkForge supervision cost was not measured.")}</li>
<li>{L("<b>미측정 항목:</b> 250W 대 300W의 tok/s, CUDA 그래프 상태의 1M 콜드 읽기 시간, 벽 전력, 같은 방법으로 잰 Inkling 대 Qwen4 비교.", "<b>Not measured:</b> tok/s at 250 vs 300 W, cold 1M prefill with CUDA graphs, wall power, a like-for-like Inkling vs Qwen4 comparison.")}</li></ul>""")

    a(f"""<footer><p><b>{L("자료", "Sources")}</b> — {L("vLLM 컨테이너 시작·통계 로그, 벤치마크 결과 파일, 하네스 metrics·trace 기록(호출 1,550건), InkForge 실행 기록 46개(호출 3,695건), opencode 세션 DB(세션 30개·메시지 7,331개), 감독 Claude 세션의 usage 기록, gpu2 netdata, 모드 전환 기록. 공개 지표: ",
"vLLM container startup and stats logs, benchmark result files, harness metrics and traces (1,550 calls), 46 InkForge run records (3,695 calls), the opencode session DB (30 sessions, 7,331 messages), usage records of supervising Claude sessions, gpu2 netdata, mode-switch history. Public data: ")}
<a href="https://www.vals.ai/models/thinkingmachines_inkling-2-mini">Vals AI — Inkling 2 Mini</a> · <a href="https://www.vals.ai/benchmarks/vals_index">Vals Index</a> · <a href="https://artificialanalysis.ai/articles/inkling-2-mini">Artificial Analysis — Inkling 2 Mini</a> · <a href="https://recipes.vllm.ai/thinkingmachines/Inkling-2-Mini">vLLM recipe</a>.</p>
<p>{L("사용자 인용은 원문이며 맞춤법만 고쳤습니다. 시각은 모두 KST입니다. 「계산」은 기록된 값에서 산술로 얻은 값, 「추정」은 가정이 들어간 값입니다.",
"Quotes are the owner's own words, translated from Korean. All times are KST. “Derived” means arithmetic on recorded values; “estimate” involves assumptions.")}</p>
<p><b>{L("후속 기록", "Follow-up")}</b> — {L('같은 게임을 Qwen4-35B-A3B로 처음부터 다시 만든 하루의 개발 과정과 중간 진단: <a href="https://github.com/gonni/qwen4-35b-a3b-game-report">Qwen4-35B-A3B로 게임을 다시 만든 하루</a>', 'The same game rebuilt from scratch with Qwen4-35B-A3B in one day, with mid-course diagnoses: <a href="https://github.com/gonni/qwen4-35b-a3b-game-report/blob/main/README.en.md">Rebuilding a game with Qwen4-35B-A3B in one day</a>')}</p>
<p>{L('<a href="en.html">English version</a>', '<a href="ko.html">한국어판</a>')}</p></footer>""")
    return "\n".join(o)


def main():
    for lang, fname, other in (("ko", "ko.html", "en.html"), ("en", "en.html", "ko.html")):
        base.set_lang(lang)
        N[0] = 0
        title = L("Inkling 2 Mini로 게임을 만든 일주일 — 로컬 LLM 실전 분석", "A week of building games with Inkling 2 Mini — a local LLM field report")
        desc = L("RTX PRO 5000 48GB 한 장에서 Inkling 2 Mini로 게임 코딩을 맡긴 일주일의 품질·속도·비용 분석과 하이브리드 운영 권장안",
                 "Quality, speed and cost of a week of game coding with Inkling 2 Mini on one RTX PRO 5000 48GB, and a recommended hybrid setup")
        html_doc = base.page(lang, title, desc, body(), other)
        with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
            f.write(html_doc)
        print(fname, len(html_doc), "bytes,", N[0], "figures")


if __name__ == "__main__":
    main()
