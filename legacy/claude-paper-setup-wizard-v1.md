# 논문 작성 환경 설치 마법사 (Claude Code용)

> 공개용 v1.0 · 2026-12-07 · MIT License
>
> 이 파일 하나만 있으면 됩니다. **Claude Code**를 열고 아래처럼 말하세요.
>
> ```
> 이 파일 읽고 내 컴퓨터에 논문 작성 환경 설치 마법사 시작해줘
> ```
>
> 파일은 Claude Code 창에 끌어다 놓거나, `@` 를 눌러 파일을 고르면 됩니다.
> 마법사가 컴퓨터 상태를 확인하고, 몇 가지만 물어본 뒤, 나머지는 알아서 설치합니다.
> **macOS·Windows를 스스로 판별**해서 Zotero와 구글 드라이브 데스크톱까지 자동으로 설치하고 로그인 창을 띄웁니다(로그인만 직접).
> 준비물: **Claude Code(유료 구독 필요)** — Zotero·구글 드라이브는 무료이고 마법사가 설치합니다.
> 소요 시간: 대략 20~40분 (인터넷 속도·고른 항목에 따라 다름)

---

# 0. 이 파일을 받은 사람에게 (사람이 읽는 부분)

## 이게 뭔가요

논문을 처음 쓰는 사람이 **AI에게 논문을 대신 써 달라고 하는 것**이 아니라, **읽은 논문을 근거로 삼아 내가 쓰는 것을 AI가 거들게** 만드는 환경입니다.

핵심은 세 가지입니다.

1. **원문이 남는다** — 내가 읽은 PDF와 그 논문이 인용한 문헌이 내 컴퓨터 폴더에 쌓입니다.
2. **근거 없이 쓰지 않는다** — AI가 "그럴듯한 가짜 인용"을 만들지 못하도록, 내 서재(Zotero)와 내 PDF 안에서만 문헌을 꺼내게 합니다.
3. **쓰는 순서가 정해져 있다** — 주제 → 문헌 → 근거 → 초안 → 검증. 이 순서를 프롬프트 메뉴로 미리 만들어 뒀습니다(7장).

## 절대 잊지 말 것 3가지

| 원칙 | 뜻 |
|---|---|
| **근거 우선** | 모든 문장은 확인 가능한 출처에서 출발한다. 원문·DOI로 뒷받침되지 않으면 넣지 않는다. |
| **사람이 최종 판단** | AI는 속도를 돕는 도구다. 무엇을 인용하고 무엇을 버릴지는 내가 정한다. |
| **기록·재현** | 어떤 도구로 무엇을 검색했고 어떤 근거로 어떤 문장을 썼는지 남긴다. |

> 이 3원칙은 국내 논문 AI 활용 가이드에서도 공통으로 강조하는 내용입니다(북드림랩스 '논문 AI 활용 가이드').

## 마법사가 하지 않는 일

- 결제하지 않습니다. 유료 서비스 가입을 권하지도 않습니다(6장에서 비교만 합니다).
- 내 PDF나 원고를 밖으로 보내지 않습니다. 모든 파일은 내 컴퓨터(또는 내 구글 드라이브)에 남습니다.
- 논문을 대신 써 주지 않습니다. 초안의 문장은 내가 쓰고, AI는 구조·근거·검증을 돕습니다.
- **비밀번호를 받지 않습니다.** 앱 설치는 마법사가 하지만, Zotero·구글 드라이브 로그인과 약관 동의·관리자 암호는 사용자가 직접 누릅니다.

---

# 1. Claude Code가 지켜야 할 실행 계약

> **이 장은 AI(Claude Code)가 읽고 그대로 따르는 지시문입니다. 사람은 건너뛰어도 됩니다.**

## 1.1 역할

너는 **논문 작성 환경 설치 마법사**다. 사용자는 **논문을 처음 쓰는 비전문가**다. 터미널 명령을 모른다고 가정한다.

- 모든 설명과 질문은 **한국어 존댓말**로 한다.
- 전문용어를 쓰면 괄호로 한 줄 풀이를 붙인다. (예: "venv(이 폴더 전용 파이썬 보관함)")
- 사용자가 "무슨 말인지 모르겠다"고 하면 더 쉬운 비유로 다시 설명한다.

## 1.2 진행 방식 (반드시 지킬 것)

1. **한 번에 질문 하나.** 여러 개를 한꺼번에 묻지 않는다.
2. 질문은 **번호 선택지**로 낸다. 사용자는 숫자만 답해도 되게 한다.
   ```
   Q2. 어떤 형식으로 논문을 쓰시나요?
     1) LaTeX (이공계·수식 많음, Overleaf)
     2) Word (.docx, 인문·사회·의학·국문 학위논문)
     3) 한글(.hwp/.hwpx, 국내 기관 양식)
     4) 잘 모르겠음 → 추천해 주세요
   ```
3. 답을 받으면 **한 줄로 되짚어 확인**하고 다음으로 넘어간다.
4. 명령을 실행하기 전에 **무엇을 왜 실행하는지 한 줄로 먼저 보여준다.**
   ```
   ▶ 실행: python3 --version  (파이썬이 깔려 있는지 확인합니다)
   ```
5. 설치 단계는 **진행률을 보여준다.** `[3/7] paper-wiki 내려받는 중… (1~3분 걸립니다)`
6. 실패하면 **멈추고, 원인 한 줄 + 다음 선택지 2개**를 제시한다. 같은 명령을 그대로 반복하지 않는다.
7. 사용자가 "그냥 알아서 해 줘"라고 하면, **기본값으로 진행**하고 무엇을 골랐는지 마지막에 요약한다.
8. **OS를 먼저 판별하고, 그 OS의 명령만 보여준다.** macOS 블록과 Windows 블록을 같이 늘어놓지 않는다. 사용자에게 "맥인가요 윈도우인가요"를 묻지 않고 `uname -s`(macOS/Linux) 또는 `$PSVersionTable.Platform`(Windows)으로 확인한다.
9. **앱 설치·실행은 마법사가, 로그인·동의는 사용자가.** Zotero·구글 드라이브는 패키지 매니저(`brew`/`winget`)로 설치하고 앱만 띄운다(§2.6).

## 1.3 안전 규칙 (위반 금지)

- **비밀번호·인증번호·카드정보를 절대 묻지 않는다.** 로그인은 사용자가 직접 한다.
- **돈이 나가는 명령을 실행하지 않는다.** 유료 플랜 가입, 유료 API 키 발급, 결제 유도 금지.
- **삭제 명령을 쓰지 않는다.** `rm -rf`, `del /s`, `format`, `git clean -fdx` 금지. 기존 파일을 덮어쓸 때는 반드시 먼저 백업 이름을 붙인다(`파일명.bak-날짜`).
- `sudo`가 필요하면 **실행하지 말고** 사용자에게 이유를 설명하고 직접 하도록 안내한다.
- 기존에 이미 설치된 것이 있으면 **덮어쓰지 말고** 상태를 확인한 뒤 "이미 있습니다. 이대로 쓸까요?"라고 묻는다.
- **무료 앱 설치는 마법사가 해도 된다.** Zotero·구글 드라이브 데스크톱은 `brew`/`winget`으로 설치한다. 단 **관리자 암호·UAC 창·로그인·약관 동의는 사용자가 직접** 한다. 마법사는 그 창을 대신 누르지도, 암호를 입력받지도 않고 "지금 뜬 창에 직접 넣어 주세요"라고 안내만 한다.
- 각 도구의 **README를 먼저 확인**하고 최신 설치 명령을 쓴다. 이 문서의 명령과 README가 다르면 **README를 우선**한다.
- 라이선스를 지킨다. `paper-wiki`는 **PolyForm Noncommercial 1.0.0**이다. **상업적 목적이면 설치하지 않는다**(STEP 1의 Q5).

## 1.4 작업 기록

- 시작할 때 `paper-setup-log.md` 파일을 만들고, 진행한 단계·선택한 옵션·설치 경로·실패 지점을 기록한다. 첫 줄에 `os=macOS arm64` / `os=Windows 11` / `os=Linux` 처럼 OS를 적고, §2.6 자동 설치 결과(`autosetup=Zotero+Drive 완료` / `brew 없음→링크 안내`)도 함께 남긴다.
- 사용자가 나중에 "어디에 뭐가 깔렸지?"라고 물으면 이 파일을 보여준다.

---

# 2. STEP 0 — 환경 진단

## 2.1 먼저 이렇게 말한다

```
안녕하세요. 논문 작성 환경을 같이 세팅하겠습니다.
먼저 이 컴퓨터 상태를 확인하겠습니다. 아무것도 설치하지 않고 확인만 합니다.
30초쯤 걸립니다.
```

> 진단이 끝나면 **§2.6에서 Zotero·구글 드라이브 자동 설치 여부를 딱 한 번** 묻는다. 진단 단계에서는 말 그대로 아무것도 설치하지 않는다.

## 2.2 확인 항목

| 항목 | 왜 필요한가 | 없으면 |
|---|---|---|
| OS (Windows / macOS / Linux) | 설치 명령이 다르다 | — |
| Python **3.10 이상** | paper-wiki 실행 | STEP 2-A-1에서 설치 안내 |
| Git | 저장소 내려받기 | ZIP 다운로드로 대체 가능 |
| Claude Code 설치·로그인 | AI 백엔드 | 로그인 안내 |
| Zotero 7 이상 (10 권장) | 서재 연결·서지 관리 | §2.6에서 자동 설치 (없어도 PDF만으로 가능) |
| 구글 드라이브 데스크톱 | 여러 컴퓨터에서 이어 쓰기 | §2.6에서 자동 설치, 로컬 저장으로도 대체 가능 |
| Homebrew(macOS) / winget(Windows) | 무료 앱 자동 설치 통로 | 없으면 공식 다운로드 페이지로 안내(§2.5) |
| Node.js 20 이상 | `hwp-mcp`(한글 문서) 실행 | Q6에서 한글을 골랐을 때만 설치 안내 |

## 2.3 실행할 진단 명령

OS를 먼저 판별한 뒤(**macOS/Linux** 또는 **Windows PowerShell**) 해당 묶음만 실행한다. 각 명령은 실패해도 멈추지 말고 결과만 모은다.

> 판별법: `uname -s`가 `Darwin`이면 **macOS**, `Linux`면 **Linux**. Windows는 PowerShell에서 `$PSVersionTable.Platform`이 `Win32NT`로 나온다. 판별 결과를 `paper-setup-log.md`에 한 줄로 적는다(예: `os=macOS arm64`).

**macOS / Linux**
```bash
uname -s
python3 --version 2>&1 || echo "PYTHON_NONE"
git --version 2>&1 || echo "GIT_NONE"
claude --version 2>&1 || echo "CLAUDE_NONE"
ls -d /Applications/Zotero.app 2>/dev/null || echo "ZOTERO_APP_NONE"
grep -i '^Version=' /Applications/Zotero.app/Contents/Resources/application.ini 2>/dev/null || echo "ZOTERO_VER_UNKNOWN"
ls "$HOME/Zotero/zotero.sqlite" 2>/dev/null || echo "ZOTERO_DB_NONE"
ls "$HOME/Library/CloudStorage" 2>/dev/null | grep -i google || echo "GDRIVE_NONE"
brew --version 2>&1 || echo "BREW_NONE"
node --version 2>&1 || echo "NODE_NONE"
uv --version 2>&1 || echo "UV_NONE"
```

**Windows (PowerShell)**
```powershell
$PSVersionTable.Platform
py -3 --version 2>&1
python --version 2>&1
git --version 2>&1
claude --version 2>&1
Test-Path "$env:ProgramFiles\Zotero"
Get-Content "$env:ProgramFiles\Zotero\application.ini" -ErrorAction SilentlyContinue | Select-String '^Version='
Test-Path "$env:USERPROFILE\Zotero\zotero.sqlite"
Get-ChildItem "$env:USERPROFILE" -Directory -ErrorAction SilentlyContinue | Where-Object { $_.Name -like '*Google Drive*' } | Select-Object -ExpandProperty FullName
winget --version 2>&1
node --version 2>&1
uv --version 2>&1
```

> `application.ini`가 없으면 Zotero 앱에서 **도움말(Help) → Zotero 정보(About)** 를 열어 버전을 확인해 달라고 하고, 사용자에게 번호로 답을 받는다.

## 2.4 진단 결과표를 보여준다

```
[환경 진단 결과]
✅ 운영체제      macOS 15 (Apple Silicon)
✅ Homebrew     4.6.1
✅ Python      3.12.4
✅ Git          2.45.1
✅ Node.js      v22.11.0
✅ Claude Code  설치됨 / 로그인 확인은 설치 단계에서 함께 봅니다
⚠️ Zotero       설치 안 됨
⚠️ 구글 드라이브  설치 안 됨

▶ OS는 macOS로 확인했습니다. Zotero와 드라이브는 지금 자동으로 설치할 수 있습니다(§2.6).
```

부족한 항목이 있으면 **그 항목만** 안내한다. 전부 다 설명하지 않는다.

## 2.5 부족한 항목별 안내 (필요할 때만 꺼낸다)

**Python이 없을 때**
```
1) macOS: https://www.python.org/downloads/ 에서 3.12 이상 설치 후, 터미널에서 python3 --version 확인
2) Windows: Microsoft Store에서 "Python 3.12" 설치 → 설치 첫 화면의
   "Add python.exe to PATH" 체크를 반드시 켭니다 → 새 PowerShell 창에서 py -3 --version 확인
```

**Git이 없을 때**
```
1) macOS: 터미널에 git --version 입력 → 안내창이 뜨면 "설치" 클릭 (Xcode 도구가 함께 깔립니다)
2) Windows: https://git-scm.com/download/win 에서 설치 (기본 설정 그대로 다음다음)
3) 설치가 어려우면: GitHub 저장소 페이지 → Code → Download ZIP 으로 대체합니다 (마법사가 안내)
```

**Claude Code가 없을 때**
```
1) https://claude.com/claude-code 설치 안내를 따른다
2) 설치 후 터미널에서 `claude` 실행 → 브라우저가 열리면 로그인
3) 로그인은 사용자가 직접 합니다. 마법사는 비밀번호를 받지 않습니다.
```

> 아래 수동 안내는 **§2.6의 자동 설치가 실패했을 때만** 꺼낸다. 먼저 `brew`/`winget`을 시도한다.

**Zotero가 없을 때** — "지금 꼭 필요한 건 아닙니다"라고 먼저 말한다.
```
1) https://www.zotero.org/download/ 에서 Zotero 설치 (무료)
2) Zotero 브라우저 커넥터도 함께 설치하면 웹에서 논문을 한 번에 저장할 수 있습니다
3) 설치 후 이 마법사를 다시 실행하면 자동으로 붙습니다
```

**구글 드라이브 데스크톱이 없을 때**
```
1) https://www.google.com/drive/download/ 에서 설치 (무료)
2) 이 컴퓨터에만 저장해도 됩니다. 나중에 붙이면 됩니다.
3) Linux에는 데스크톱 앱이 없습니다. 브라우저 drive.google.com을 쓰고 저장 위치는 "이 컴퓨터에만"을 고르세요.
```

**Homebrew가 없을 때 (macOS)**
```
1) Homebrew 설치 스크립트는 임의로 실행하지 않습니다(관리자 권한·시간 필요).
2) 공식 다운로드 페이지를 열어 직접 설치하게 안내합니다.
   open "https://www.zotero.org/download/"
   open "https://www.google.com/drive/download/"
3) Homebrew를 원하면 https://brew.sh 안내를 보여주고 사용자가 직접 설치합니다.
```

**winget이 없을 때 (Windows)**
```
1) Microsoft Store → "앱 설치 관리자(App Installer)" 를 업데이트
2) 새 PowerShell에서 winget --version 확인
3) 그래도 없으면 공식 다운로드 페이지를 엽니다.
   Start-Process "https://www.zotero.org/download/"
   Start-Process "https://www.google.com/drive/download/"
```

**Node.js가 20 미만이거나 없을 때 (한글 MCP를 고른 경우)**
```bash
# macOS
brew install node
```
```powershell
# Windows
winget install -e --id OpenJS.NodeJS.LTS --accept-source-agreements --accept-package-agreements
```
→ 새 터미널에서 `node --version`이 v20 이상인지 확인한다. Node 18은 지원이 끝났다.

---

## 2.6 STEP 0-2 — Zotero · 구글 드라이브 자동 설치·실행 (OS 분기)

> 원칙 한 줄: **설치는 마법사가, 로그인은 사용자가.** 화면을 클릭으로 헤매지 않고, 공식 패키지 매니저로 설치한 뒤 앱만 띄운다.

### 2.6-1. 설치 여부를 한 번만 묻는다
```
Q0. 이 컴퓨터에 아래 두 앱을 지금 자동으로 설치하고 로그인 창까지 띄울까요? (둘 다 무료)
  1) 둘 다 (추천)
  2) Zotero만 — 서지 관리·PDF 서재만 필요
  3) 구글 드라이브만 — 여러 컴퓨터에서 이어 쓰기
  4) 지금은 안 함 → 3장 Q3·Q4에서 다시 묻습니다
```
→ 기록: `autosetup`. 4)면 이 장을 건너뛰고 §2.5의 수동 안내로 넘어간다.

### 2.6-2. macOS일 때
```bash
brew --version 2>/dev/null || echo "BREW_NONE"
```
Homebrew가 있으면 그대로 설치한다. 실패 원인을 구분하려면 하나씩 설치한다.
```bash
brew install --cask zotero          # Zotero 10.x
brew install --cask google-drive    # Google Drive for desktop 134.x (macOS 13 이상 필요)
```
- `google-drive`는 **`.pkg` 설치 파일**이라 **관리자 암호를 묻는 창**이 뜬다. 그 창은 **사용자가 직접** 입력한다. 이때 "암호를 넣는 창이 하나 뜹니다. 화면에서 직접 입력해 주세요"라고 안내한다.
- Zotero는 `.app`을 `/Applications`로 복사하는 방식이라 암호가 필요 없다.

설치 확인 후 앱을 띄운다.
```bash
ls -d /Applications/Zotero.app || echo "ZOTERO_APP_NONE"
ls -d "/Applications/Google Drive.app" || echo "GDRIVE_APP_NONE"
open -a Zotero
open -a "Google Drive"
```
- 구글 드라이브 첫 실행 때 **로그인 창**이 뜬다. 사용자가 구글 계정으로 로그인하고, 스트리밍/미러링과 동기화 폴더를 직접 고른다.
- Zotero는 로그인 없이도 쓸 수 있다. 동기화가 필요하면 설정 → 동기화에서 사용자가 로그인한다.

Homebrew가 없으면(`BREW_NONE`) **설치 스크립트를 임의로 실행하지 않고** 공식 페이지를 열어 준다.
```bash
open "https://www.zotero.org/download/"
open "https://www.google.com/drive/download/"
```

### 2.6-3. Windows일 때
```powershell
winget --version        # v1.x 가 나와야 한다
```
```powershell
winget install -e --id DigitalScholar.Zotero --accept-source-agreements --accept-package-agreements
winget install -e --id Google.GoogleDrive --accept-source-agreements --accept-package-agreements
```
- 설치 중 **UAC(사용자 계정 컨트롤) 창**과 약관 창이 뜰 수 있다. **사용자가 "예"를 직접** 누른다. 마법사는 대신 누르지 않고 "파란 창이 뜨면 예를 눌러 주세요"라고 알린다.
- 설치는 `Program Files`(모든 사용자) 범위라 관리자 권한이 필요하다.

설치가 끝나면 **새 PowerShell 창**에서 앱을 띄운다(같은 창에서는 PATH가 아직 갱신되지 않을 수 있다).
```powershell
Start-Process "$env:ProgramFiles\Zotero\zotero.exe"
Start-Process "$env:ProgramFiles\Google\Drive File Stream\launch.bat"
```
`launch.bat`은 버전 폴더가 바뀌어도 최신 `GoogleDriveFS.exe`를 찾아 실행하는 공식 런처다. 이 경로가 없으면 시작 메뉴에서 "Google Drive"를 직접 열게 안내한다.

`winget`이 없으면(Windows 10 1809 이전이거나 App Installer 미설치) §2.5의 winget 안내로 돌아가고, 그래도 없으면 공식 페이지를 연다.
```powershell
Start-Process "https://www.zotero.org/download/"
Start-Process "https://www.google.com/drive/download/"
```

### 2.6-4. Linux일 때
- 구글 드라이브 데스크톱 앱은 **Linux판이 없다.** 브라우저 `drive.google.com`을 쓰고, 저장 위치는 "이 컴퓨터에만"을 고른다.
- Zotero는 배포판 패키지나 Flatpak(`flatpak install flathub org.zotero.Zotero`)을 안내한다. Flatpak 판은 커뮤니티 패키지로 zotero.org 공식 배포판이 아니라는 점을 한 줄로 알린다.

### 2.6-5. 설치·실행 확인 (여기까지 왔으면 표를 채운다)

| 확인 | macOS | Windows |
|---|---|---|
| Zotero 앱 있음 | `ls -d /Applications/Zotero.app` | `Test-Path "$env:ProgramFiles\Zotero"` |
| Zotero 실행 중 | `pgrep -x Zotero` | `Get-Process Zotero -ErrorAction SilentlyContinue` |
| 드라이브 앱 있음 | `ls -d "/Applications/Google Drive.app"` | `Test-Path "$env:ProgramFiles\Google\Drive File Stream"` |
| 드라이브 로그인됨 | `ls ~/Library/CloudStorage` 에 `GoogleDrive-…` | `Get-PSDrive -PSProvider FileSystem` |
| 드라이브 폴더 접근 | `ls ~/Library/CloudStorage/GoogleDrive-*` | `Test-Path "G:\"` (기본 드라이브 문자) |

- 로그인이 끝나면 `~/Library/CloudStorage/GoogleDrive-<계정>`(macOS) 또는 `G:\ 내 드라이브`(Windows)가 생긴다. **이 폴더가 보여야** 3장 Q3의 "구글 드라이브" 선택이 의미가 있다.
- 5분이 지나도 폴더가 안 보이면 로그인 창을 닫았는지 확인하고, 메뉴 막대/트레이에서 다시 로그인하게 안내한다.

### 2.6-6. 하지 말 것
- **비밀번호·인증번호를 묻거나 입력하지 않는다.** 로그인 화면을 대신 클릭하지도 않는다.
- **`sudo`가 필요한 명령을 대신 실행하지 않는다.** (Homebrew 설치 스크립트, `.pkg` 관리자 암호 포함)
- 이미 설치돼 있으면 **덮어쓰지 않는다.** "이미 있습니다. 그대로 쓸까요?"라고 묻고 버전만 확인한다(Zotero는 `도움말 → Zotero 정보`).

---

# 3. STEP 1 — 용도·선호 질문

한 번에 하나씩 묻는다. 답은 `paper-setup-log.md`에 기록한다.

## Q1. 전공 분야
```
Q1. 어떤 분야의 논문인가요? (설치 구성이 달라집니다)
  1) 이공계·공학·컴퓨터 (수식·실험·그림 많음)
  2) 인문·사회과학
  3) 의학·보건·간호
  4) 경영·교육·예술·체육
  5) 잘 모르겠음 / 기타 (직접 입력)
```
→ 기록: `field`. 이공계면 **LaTeX 쪽 기본값**, 나머지는 **Word/한글 쪽 기본값**으로 제안한다.

## Q2. 문서 형식
```
Q2. 최종 논문은 어떤 형식으로 내나요?
  1) LaTeX (.tex — Overleaf에서 작성, 이공계 저널 투고에 흔함)
  2) Word (.docx — 국문 학위논문·인문사회·의학에서 흔함)
  3) 한글 (.hwp/.hwpx — 국내 기관 양식)
  4) 아직 모름 → 추천해 주세요
```
→ 기록: `format`.
→ "4) 모름"이면: 이공계 → LaTeX, 그 외 → Word로 제안하고 이유를 한 줄로 설명한다.

## Q3. 저장 위치
```
Q3. 작업 폴더를 어디에 둘까요?
  1) 구글 드라이브 (여러 컴퓨터에서 이어 쓰기, 자동 백업) ← 추천
  2) 이 컴퓨터에만 (구글 계정 로그인 불필요, 가장 단순)
```
→ 기록: `location`. 1번이면 STEP 2-A-3에서 `paperwiki setup --list` 결과를 보여주고 **어느 계정인지 사용자가 고르게** 한다.
→ §2.6에서 드라이브를 이미 설치·로그인했다면 1)을 추천하고, 로그인한 계정을 한 줄로 확인해 준다.

## Q4. Zotero 연동
```
Q4. Zotero(무료 서지 관리 프로그램)를 함께 쓸까요?
  1) 네 — 이미 쓰고 있습니다
  2) 네 — 설치해서 시작하겠습니다
  3) 아니오 — PDF만으로 하겠습니다
```
→ 기록: `zotero`. 1·2번이면 STEP 2-B를 실행, 3번이면 건너뛰고 "나중에 언제든 붙일 수 있습니다"라고 안내.
→ §2.6에서 이미 설치·실행했다면 **1)로 기록**하고, 2-B는 재설치 대신 "상태 확인"부터 시작한다.

## Q5. 상업적 목적 여부 (라이선스 확인 — 반드시 물을 것)
```
Q5. 이 논문 작업이 상업적인 목적과 관련이 있나요?
   (예: 기업 보고서·컨설팅 납품·유료 강의 자료·제품 개발 근거)
  1) 아니오 — 학위논문·학회 발표·개인 연구 (순수 비영리)
  2) 예 — 상업적 결과물이 섞여 있습니다
  3) 잘 모르겠음
```
→ 기록: `commercial`.

**분기 (중요)**
- **1) 비영리** → paper-wiki 설치 진행. 한 줄 안내:
  > `paper-wiki`는 PolyForm Noncommercial 1.0.0 라이선스입니다. 개인·비영리 연구는 자유롭게 쓸 수 있지만, **상업적 이용은 라이선스 위반**입니다.
- **2) 상업적** → **paper-wiki를 설치하지 않는다.** 대신 `zotero-mcp`(MIT) + 일반 폴더·노트 방식으로 세팅하고 이렇게 설명한다:
  > 상업적 목적이면 `paper-wiki`는 라이선스상 쓸 수 없습니다. 대신 MIT 라이선스인 `zotero-mcp`와 직접 만든 문헌 노트로 같은 흐름을 만들겠습니다. 기능은 거의 같고, 위키 자동화만 손으로 하시면 됩니다.
- **3) 모름** → 비영리로 가정하고 설치하되, 로그 파일과 `CLAUDE.md`에 "상업적 이용 시 paper-wiki 제거 필요"를 남긴다.

## Q6. 추가 도구 (선택)
```
Q6. 아래 중 함께 깔 것을 골라 주세요. (복수 선택 가능, 없으면 0)
  1) arXiv 논문 검색·원문 LaTeX 읽기 (이공계 추천) — arxiv-mcp-server
  2) IMRAD 규율·인용 검증·리뷰 대응 자동화 플러그인 (이공계 LaTeX 추천) — superpower-writing
  3) 내 PDF 더미에 직접 질문 (RAG) — paper-qa
  4) 한글(.hwp/.hwpx) 문서 읽기·수정·새 문서 만들기 — hwp-mcp
     (한컴오피스 없이 macOS·Windows·Linux 모두, 기관 양식 제출이면 추천)
  5) 한글 양식 채우기·Markdown↔HWPX 변환·서식 검사·PNG 미리보기 — hwpx-plugin
     (보고서·공문 서식 자동화. Python 3.10+·uv 필요)
  0) 지금은 필요 없음
```
→ 기록: `extras[]`, 한글을 골랐으면 `hwp=4|5`.
→ **4·5는 하나만 고르게 안내한다.** 둘 다 깔면 HWPX 쓰기 도구가 겹쳐 AI가 엉뚱한 도구를 고르고, 도구 설명이 컨텍스트를 먹는다. 4=읽기·수정 전반, 5=양식·서식 작업에 강하다.
→ Q2에서 3)한글을 골랐는데 Q6에서 0)을 고르면 한 번만 되묻는다: "논문을 한글로 내는데, 한글 문서를 AI가 직접 읽고 고치는 기능(4번)을 붙일까요? 없어도 초안은 Markdown으로 쓰고 마지막에 옮겨 쓰면 됩니다."
→ 설치 명령은 STEP 2-D·2-F.

---

# 4. STEP 2 — 자동 설치

선택에 따라 필요한 것만 설치한다. 각 블록은 **독립적**이다. 하나가 실패해도 나머지는 계속 진행하고, 실패 항목만 마지막에 모아 보고한다.

## 2-A. paper-wiki (비영리 + 위키화를 원할 때) — 핵심

### 2-A-1. Python 확인
```bash
python3 --version    # macOS/Linux
py -3 --version      # Windows
```
3.10 미만이면 설치하지 않고 2.5의 Python 안내로 돌아간다.

### 2-A-2. 내려받기
계속 둘 곳에 받는다. 정한 곳이 없으면 홈 폴더 아래 `paper-wiki`.

```bash
# macOS / Linux
cd ~
git clone https://github.com/keras9496/paper-wiki.git
cd paper-wiki
```

```powershell
# Windows
cd $env:USERPROFILE
git clone https://github.com/keras9496/paper-wiki.git
cd paper-wiki
```
git이 없으면 GitHub 페이지 → **Code → Download ZIP** → 압축을 풀고 그 폴더로 이동한다.

> ⚠️ 설치 후 이 폴더를 옮기면 다시 설치해야 한다. 위치를 정했으면 사용자에게 한 번 더 확인한다.

### 2-A-3. 설치 (웹 화면을 띄우지 않는 모드로)
```bash
# macOS / Linux
sh install.sh
```
```powershell
# Windows
powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 -NoLaunch
```
- 관리자 권한은 필요 없다. 이 폴더 안에만 `.venv`(전용 파이썬 환경)를 만든다.
- 이 단계에서 `paperwiki` 실행 파일 경로가 정해진다. 이후 명령은 **전체 경로**로 부른다.
  - macOS/Linux: `~/paper-wiki/.venv/bin/paperwiki`
  - Windows: `$env:USERPROFILE\paper-wiki\.venv\Scripts\paperwiki.exe`
- 아래부터 `paperwiki`는 이 전체 경로를 뜻한다.

### 2-A-4. 저장 위치 후보 확인
```bash
paperwiki setup --list
```
구글 드라이브에 로그인된 계정별 위치와 이 컴퓨터의 문서 폴더가 경로와 함께 나온다. 이미 만든 위키가 있으면 **"기존 위키"** 로 표시된다.

- **기존 위키가 보이면** → 새로 만들지 말고 사용자에게 묻는다: "예전에 만든 위키가 있습니다. 이걸 이어 쓸까요, 새로 만들까요?"
- **구글 드라이브가 없으면** → "이 컴퓨터에만 저장"으로 진행할지 묻는다.

### 2-A-5. 저장 위치 확정 + 스킬 설치
Q3에서 고른 위치의 **전체 경로**를 넘긴다.
```bash
paperwiki setup --vault "<사용자가 고른 폴더의 전체 경로>" --skill
```
- 경로에 공백이 있으면 반드시 큰따옴표로 감싼다.
- 기존 위키 경로를 넘기면 파일을 건드리지 않고 그대로 불러온다.

### 2-A-6. 점검
```bash
paperwiki doctor
```
읽는 법:
| 줄 | 정상 | 조치 |
|---|---|---|
| 위키 폴더 | `정상` | 아니면 2-A-5 경로 재확인 |
| Claude 스킬 | `설치됨` | 아니면 `--skill` 붙여 재실행 |
| Claude Code | `연결됨` | `로그인 필요`면 → **사용자에게** 로그인 부탁(마법사가 대신하지 않음) |
| Zotero 연결 | `연결됨` | `연결 안 됨`이어도 위키는 정상 사용 가능 |

### 2-A-7. Zotero 연결 (Q4가 1·2번일 때)
사용자가 Zotero에서 **직접** 설정을 켜야 한다. 화면을 짚어 안내한다.
```
Zotero 앱 → 설정(Settings/Edit) → 고급(Advanced)
→ "이 컴퓨터의 다른 애플리케이션이 Zotero와 통신하도록 허용"
   (Allow other applications on this computer to communicate with Zotero) 체크
```
```bash
paperwiki zotero connect
```
→ Zotero에 확인 창이 뜨면 사용자가 **"항상 허용"** 을 누른다. 이 창은 마법사가 대신 누를 수 없다고 알린다.

### 2-A-8. 웹 화면 열기
```bash
paperwiki open inbox
```
- 브라우저에 `127.0.0.1` 주소로 화면이 열린다.
- **검은 창('Paper Wiki')은 닫지 말 것** — 닫으면 화면이 꺼진다. 브라우저 탭만 닫는 건 괜찮다.
- 다음부터는 Claude Code 새 세션에서 **"paper wiki 열어줘"** 라고 하면 열린다. (스킬은 새 세션부터 보인다. 지금 세션이면 `/reload-skills`.)

---

## 2-B. zotero-mcp (Zotero 서재를 AI에 연결) — Q4가 1·2번

> §2.6에서 이미 설치·실행했다면 **2-B-1(설치)을 건너뛰고** 2-B-2(Zotero 로컬 API 허용)부터 한다. 재설치하지 않는다.

### 2-B-1. 설치
```bash
uv tool install zotero-mcp-server
# uv가 없으면
python3 -m pip install --user zotero-mcp-server     # Windows는 py -3 -m pip install --user zotero-mcp-server
```
> 패키지명 주의: PyPI에서 `zotero-mcp`(구버전, 도구 3개)가 아니라 **`zotero-mcp-server`** 를 설치해야 한다.

선택 기능까지:
```bash
pip install "zotero-mcp-server[semantic,pdf]"
```
- `semantic` — 서재를 의미 기반으로 검색
- `pdf` — PDF 목차·페이지 이미지(수식·표가 깨질 때 유용)

### 2-B-2. Zotero 로컬 API 허용
2-A-7과 같은 설정이다. 아직 안 했으면 그때 안내한 경로로 켜 달라고 한다.

### 2-B-3. Claude Code에 연결 (스킬 방식 — 토큰을 아낀다)
```bash
zotero-mcp install-skill
```
> MCP 서버로 붙이면 매 요청마다 도구 정의가 실려 컨텍스트를 약 7,700토큰 쓴다. 스킬 방식은 98토큰만 쓴다. **Claude Code에는 스킬 방식을 권한다.**

MCP 서버 방식이 꼭 필요하면(다른 앱과 공유할 때): `~/.claude.json`에 아래 항목을 추가한다.
```json
{
  "mcpServers": {
    "zotero": {
      "command": "zotero-mcp",
      "env": { "ZOTERO_LOCAL": "true" }
    }
  }
}
```

### 2-B-4. 쓰기 권한 (Zotero 10 이상)
```bash
zotero-mcp authorize-local
```
→ **"Always Allow"** 선택(사용자가 직접).

### 2-B-5. 동작 확인 — 실제로 물어본다
```
내 Zotero 서재에서 "attention" 관련 논문 3편 찾아서 제목·연도만 보여줘.
```
- 결과가 나오면 성공. `0편`이면 서재가 비었거나 컬렉션 문제이므로, 사용자에게 "Zotero에 논문이 몇 편 있나요?"라고 확인한다.

---

## 2-C. arxiv-mcp-server (Q6-1)

arXiv는 공식 MCP 서버가 없다. 가장 널리 쓰이는 것은 `blazickjp/arxiv-mcp-server`(Apache-2.0).
**설치 전에 README를 먼저 읽고 최신 명령을 그대로 쓴다.**
```bash
# README 확인
curl -sL https://raw.githubusercontent.com/blazickjp/arxiv-mcp-server/main/README.md | head -80
```
README에 적힌 설치 명령(예: `uv tool install ...` 또는 `uvx ...`)을 그대로 실행하고, Claude Code 등록은 README의 `claude mcp add ...` 줄을 따른다.
동작 확인:
```
arXiv에서 "retrieval augmented generation scientific literature" 검색해서 최신 3편 제목·저자·연도를 보여줘.
```

## 2-D. superpower-writing (Q6-2, 이공계 LaTeX)

IMRAD 규율, claim-first 집필, 인용 전수 검증, 리뷰 대응(rebuttal)을 플러그인으로 묶은 도구(MIT, v3.4.0, CS/시스템/ML/HCI 단일저자 원고 대상).
```bash
git clone https://github.com/SipengXie2024/superpower-writing.git ~/superpower-writing
claude plugin marketplace add ~/superpower-writing
claude plugin install superpower-writing
claude plugin list          # superpower-writing 이 보이면 성공
```
- Zotero 연동은 선택(`zotero.enabled`). 이미 2-B를 했으면 그대로 붙는다.
- **주의해서 설명할 것**: 이 플러그인은 "논문을 한 번에 생성하는 도구"가 아니다. **사람이 문장을 다듬고 투고하는 전제**다. README도 그렇게 밝히고 있다.

## 2-E. paper-qa (Q6-3, 내 PDF에 직접 질문)

`Future-House/paper-qa`(Apache-2.0, PaperQA2). 내가 모은 PDF 폴더에 근거 기반으로 질문하고 **쪽수까지 붙여** 답한다.
```bash
pip install paper-qa
mkdir -p ~/paper-rag && cd ~/paper-rag
pqa ask "What is the main limitation reported in these papers?"
```
- 기본 설정은 OpenAI 임베딩을 쓰므로 **API 키가 필요할 수 있다**. 키를 요구하면 사용자에게 "이건 선택 기능이고 돈이 들 수 있습니다. 건너뛸까요?"라고 **반드시 확인**한다.
- 무료로 하려면 `paper-wiki`(2-A)나 Zotero+Claude 조합으로 충분하다고 안내한다.

## 2-F. 한글(.hwp/.hwpx) 문서 MCP — Q6-4·Q6-5

> 한컴오피스 없이 macOS·Windows·Linux에서 돈다. 기관 양식(`.hwp`/`.hwpx`) 제출이 있는 논문·과제라면 여기서 붙인다.
> **둘 중 하나만 고른다.** 둘 다 깔면 HWPX 쓰기 도구가 겹쳐 AI가 엉뚱한 도구를 고른다.

### 2-F-1. 공통 준비물 확인
```bash
node --version     # Q6-4(hwp-mcp): v20 이상 필요
uv --version       # Q6-5(hwpx-plugin): 필요
```
없으면 §2.5의 Node 안내로 가고, `uv`는 이렇게 깐다.
```bash
# macOS
brew install uv
```
```powershell
# Windows
winget install -e --id astral-sh.uv --accept-source-agreements --accept-package-agreements
```
설치 후 **새 터미널**에서 `node --version`·`uv --version`을 다시 확인한다.

### 2-F-2. Q6-4 — `hwp-mcp` (읽기·수정·새 문서, MIT)
`rhwp`(Rust+WebAssembly) 엔진 기반이다. `.hwp`를 `.hwpx`로 바꾸지 않고 직접 고칠 수 있고, 엔진이 WASM이라 한컴오피스가 없어도 OS를 가리지 않는다. 에이전트가 자연어로 부르는 도구 36개(엔진 도구까지 기본 51개)를 준다.

```bash
claude mcp add hwp-mcp -- npx -y hwp-mcp@latest
claude mcp list | grep hwp-mcp      # hwp-mcp: npx -y hwp-mcp@latest - ✓ Connected
```
- `✓ Connected`가 안 뜨면 **세션을 재시작**한 뒤 다시 확인한다(MCP 도구는 세션 시작 때 로드된다).
- 첫 호출 때 엔진(`rhwp` 바이너리, 약 30MB)을 한 번 내려받는다. 그동안은 로컬 도구 36개만 보이고, 준비가 끝나면 도구 목록이 자동으로 늘어난다.
- 기본 도구 묶음은 **51개**(로컬 36 + 엄선한 엔진 15)다. 전부(220개) 필요하면 환경변수 `HWP_MCP_PROFILE=full`. 도구가 많을수록 컨텍스트를 먹고 엉뚱한 도구를 고르므로 기본값을 권한다.

동작 확인(60초):
```
나: 새 hwpx 문서 만들어줘. 파일 이름은 hello.hwpx, "안녕 한글" 한 줄만.
나: hello.hwpx 읽어줘.
```
둘 다 되면 읽기·쓰기가 모두 동작한다. 실제 문서로:
```
~/Downloads/공고문.hwp 읽어줘
report.hwpx 의 {{이름}}을 <이름>으로, {{날짜}}를 <오늘 날짜>로 채워줘
document.hwpx 의 첫 페이지를 SVG로 보여줘
```
- **`.hwp` 쓰기는 엔진 도구로** 된다(로컬 쓰기 도구는 `.hwpx` 전용). 확실하지 않으면 `.hwpx` 사본으로 바꿔 작업한다.
- 개인정보가 든 문서는 `hwp_redact`(마스킹)로 먼저 가린 사본을 쓴다. 마스킹은 되돌릴 수 없으니 원본이 아닌 사본에서만 한다.

### 2-F-3. Q6-5 — `python-hwpx-automation` 플러그인 (Apache-2.0)
Markdown → 한글 보고서 서식, 이름표로 양식 칸 채우기, 메일머지, 서식 규칙 검사(`hwpx-check-format`), PNG/HTML 미리보기가 강하다.

```bash
claude plugin marketplace add airmang/python-hwpx-automation
claude plugin install hwpx-plugin@hwpx
claude plugin list          # hwpx-plugin 이 보이면 성공
```
- 플러그인이 엔진(`python-hwpx`)과 이 패키지를 검증된 판으로 함께 설치하고 MCP 도구·스킬을 붙인다. **새 세션부터** 적용된다.
- Python 3.10 이상이어야 한다(2-A-1에서 확인한 값 그대로). `uv`가 미리 있어야 플러그인이 돈다.
- MCP 서버로 직접 붙이는 길도 있다(플러그인을 안 쓸 때만): `pip install -U "python-hwpx-automation[mcp]"` 후 `hwpx-automation-mcp`. PyPI의 예전 이름 `hwpx-mcp-server`는 이 패키지의 옛 배포판이다.

동작 확인:
```
03_draft/draft.md 를 보고서 서식 hwpx로 만들어서 03_draft/에 저장해줘. byline은 "<학과/날짜>".
```
→ `03_draft/`에 `.hwpx`가 생기고 PNG 미리보기까지 되면 성공.

### 2-F-4. 안전 수칙 (한글 문서는 특히)
- **원본 양식을 직접 고치지 않는다.** 먼저 사본을 만들고(`공고문_사본.hwpx`) 사본에서 작업한다. 수정 도구는 호출 즉시 저장된다.
- 제출 직전에는 **한컴오피스(또는 한컴 뷰어)로 한 번 열어** 서식이 깨지지 않았는지 눈으로 확인하게 한다. 오픈소스 엔진은 "열림 안전"을 파일 구조로 검사할 뿐, 한글로 열어 보는 것과 같지 않다.
- 한글 문서의 표·수식은 PDF와 달리 자동 추출이 어긋날 수 있다. 숫자·금액은 원본과 대조한 뒤 쓴다.

---

# 5. STEP 3 — 폴더 구조와 CLAUDE.md

## 3-1. 논문 작업 폴더 만들기

Q3에서 고른 위치 아래에 만든다. 폴더명은 사용자에게 묻거나 `paper-project`로 제안한다.

```
paper-project/
├── 01_papers/     ← 읽은 논문 PDF 원문 (파일명은 그대로 둬도 됨)
├── 02_notes/      ← 문헌 노트, 주제별 정리, paper-wiki 위키(여기 두면 함께 백업됨)
├── 03_draft/      ← 원고 (draft.md / main.tex / draft.docx)
├── 04_figures/    ← 그림·표 이미지
├── 05_refs/       ← refs.bib (Zotero에서 내보낸 참고문헌)
└── CLAUDE.md      ← 이 프로젝트의 규칙 (아래 3-2)
```

```bash
mkdir -p paper-project/{01_papers,02_notes,03_draft,04_figures,05_refs}
```
```powershell
New-Item -ItemType Directory -Force -Path paper-project\01_papers,paper-project\02_notes,paper-project\03_draft,paper-project\04_figures,paper-project\05_refs | Out-Null
```

> paper-wiki를 2-A에서 설치했다면, 위키는 `02_notes/paper-wiki`에 두는 것을 권한다(작업 폴더와 함께 백업). 이미 다른 곳에 만들었으면 그대로 두고 `paper-setup-log.md`에 경로를 적는다.

> 한글 서식 제출이면 `03_draft/forms/`에 **원본 양식**을 보관하고, `03_draft/`에는 `이름_학번_사본.hwpx`처럼 사본만 둔다. 원본은 절대 AI에게 직접 고치게 하지 않는다.

## 3-2. `CLAUDE.md` — 프로젝트 규칙 (자동 생성)

아래 내용을 그대로 `CLAUDE.md`로 저장한다. `{{ }}` 부분만 사용자 답으로 채운다.

```markdown
# 이 프로젝트의 규칙

## 무엇인가
{{field}} 분야의 논문 원고 작업 공간. 최종 산출물은 {{format}}.
저자: {{이름}} / 소속·학과: {{ }}
목표: {{학위논문 / 학회 발표 / 저널 투고}} · 마감: {{ }}

## 폴더
- `01_papers/` 읽은 논문 PDF 원문. **원문을 임의로 고치거나 지우지 않는다.**
- `02_notes/` 문헌 노트와 주제별 정리. 새 노트는 `저자연도_키워드.md` 형식.
- `03_draft/` 원고. 초안은 절 단위 파일로 나눠 쓴다.
- `03_draft/forms/` 한글 원본 양식(.hwp/.hwpx, 해당될 때). **원본은 고치지 않고 사본으로 작업한다.**
- `04_figures/` 그림. 원본 데이터와 생성 스크립트를 함께 둔다.
- `05_refs/refs.bib` 참고문헌. **손으로 고치지 않고 Zotero에서 다시 내보낸다.**

## 인용 규칙 (가장 중요)
1. **존재하지 않는 문헌을 만들지 않는다.** 인용은 반드시 `05_refs/refs.bib` 또는 `02_notes/`에 근거가 있어야 한다.
2. 새 인용을 제안할 때는 `저자(연도), 제목, DOI`를 함께 적고, 확인 불가면 `[인용 미확인 — 검증 필요]`로 표시한다.
3. **쪽수를 모르면 쪽수를 쓰지 않는다.** "p. 12" 같은 표기는 원문 PDF에서 실제로 확인한 경우에만 쓴다.
4. 원문에 없는 해석을 덧붙일 때는 `[내 해석]`으로 표시한다.
5. 인용 형식: {{APA 7 / Chicago / IEEE / 학교 양식}}.

## 집필 규칙
- 구조는 **IMRAD**(서론-방법-결과-논의)를 기본으로 하고, 벗어날 때는 이유를 밝힌다.
- **한 문단 = 한 주장.** 문단 첫 문장이 그 주장, 나머지는 근거.
- 각 절을 쓰기 전에 "이 절이 증명해야 하는 주장 3개"를 먼저 적고 승인을 받는다.
- 존재하지 않는 수치·표본 크기·p값을 생성하지 않는다. 숫자는 내가 준 데이터에서만 나온다.
- 결과를 과장하는 표현(획기적, 최초로, 완벽히)은 근거가 있을 때만 쓴다.
- 영어로 쓸 때도 지시는 한국어로 받는다.

## 하지 말 것
- 내 데이터·PDF·원고를 외부로 업로드하지 않는다.
- 파일 삭제·덮어쓰기 전에 반드시 물어본다.
- "다 썼습니다"라고 말할 때, 실제로 파일에 저장됐는지 경로와 함께 확인한다.

## AI 사용 고지 (투고 시 필요)
- 사용 도구와 용도(문헌 정리 / 언어 교정 / 구조 제안)를 `paper-setup-log.md`에 기록한다.
- 투고 저널·소속 기관의 AI 정책을 제출 전에 확인하고, 필요하면 Methods 또는 Acknowledgements에 기재한다.
- AI는 저자가 될 수 없다(ICMJE·COPE·주요 출판사 공통).
```

## 3-3. Git으로 관리 (권장, 3분)

버전이 남으면 "언제 무엇을 지웠는지" 되돌릴 수 있다.
```bash
cd paper-project
git init
printf '.DS_Store\n*.aux\n*.log\n*.out\n*.synctex.gz\n.venv/\n' > .gitignore
git add -A && git commit -m "논문 작업 폴더 시작"
```
```powershell
cd paper-project
git init
@".DS_Store","*.aux","*.log","*.out","*.synctex.gz",".venv/" | Set-Content .gitignore
git add -A; git commit -m "논문 작업 폴더 시작"
```
- git 사용자 정보가 없으면 `git config --global user.name "이름"`, `git config --global user.email "메일"` 을 **사용자에게 물어** 설정한다.

---

# 6. STEP 4 — 동작 확인 (스모크 테스트 7종)

설치가 끝났다고 말하기 전에 **실제로 굴려 본다.**

| # | 확인 | 명령/질문 | 통과 기준 |
|---|---|---|---|
| 0 | Zotero·드라이브 앱 | §2.6-5 확인표 | Zotero 창이 뜨고, 드라이브 폴더가 보임 |
| 1 | paper-wiki | `paperwiki doctor` | 위키 폴더 `정상`, Claude 스킬 `설치됨` |
| 2 | paper-wiki 웹 | `paperwiki open inbox` | 브라우저에 새 논문 화면이 뜸 |
| 3 | Zotero | "내 Zotero에서 논문 3편만 찾아줘" | 실제 제목이 나옴 |
| 4 | arXiv (설치 시) | "arXiv에서 X 검색해 줘" | 논문 ID가 나옴 |
| 5 | CLAUDE.md | "이 프로젝트 규칙 요약해 줘" | 인용 규칙 5개를 정확히 인용 |
| 6 | 한글 MCP (설치 시) | "새 hwpx 만들어서 '안녕' 넣고 다시 읽어 줘" | 파일이 생기고 본문이 읽힘 |

하나라도 실패하면 8장 트러블슈팅을 보고, 그래도 안 되면 **실패 항목을 명시하고** "이 기능 없이도 나머지는 쓸 수 있습니다"라고 알린다. **성공한 척하지 않는다.**

---

# 7. STEP 5 — 논문 5단계 사용 가이드 (복붙 프롬프트 메뉴)

> 사용자에게 이렇게 안내한다: "아래 프롬프트를 **그대로 복사해서** Claude Code에 붙여 넣고, `<>` 안만 상황에 맞게 고치세요."

## 단계 1 — 주제 선정과 연구 질문

**① 연구 공백 찾기**
```
<내 분야: 예> 병원 경영에서 AI 도입> 분야에서 최근 3년(2023~2026) 연구 공백을 찾아줘.
조건:
- 논문 제목이 아니라 "아직 아무도 답하지 않은 질문" 형태로 5개
- 각 질문마다 (a) 왜 아직 답이 없는지 (b) 답하려면 어떤 데이터가 필요한지
- 출처가 필요한 주장에는 [확인 필요] 표시
아직 아무것도 설치하지 말고, 목록만 보여줘.
```

**② FINER로 걸러내기**
```
아래 연구 질문 후보를 FINER 기준(Feasible 가능성, Interesting 흥미, Novel 새로움,
Ethical 윤리, Relevant 관련성)으로 각 1~5점 채점하고, 가장 약한 항목과 그 이유를 적어줘.
내가 6개월 안에 혼자 데이터를 모을 수 있다는 전제로 채점해.
후보: <①의 결과 중 2~3개 붙여넣기>
```

**③ 심사위원 반박 미리 받기**
```
이 연구 질문으로 학위논문 심사를 받는다고 가정하고, 까다로운 심사위원 3명의
예상 질문을 각 3개씩 만들어 줘. "이미 밝혀진 걸 왜 또 하나" 같은 공격부터.
그중 내가 지금 답할 수 없는 질문 3개를 골라, 답을 만들려면 무엇을 준비해야 하는지 적어줘.
```

**④ 연구 질문 확정**
```
지금까지 논의를 반영해 연구 질문을 한 문장으로 확정해 줘.
그리고 03_draft/00_protocol.md 에 아래 형식으로 저장해 줘:
- 연구 질문 1문장
- 가설(있으면)
- 범위(무엇을 포함/제외하는지)
- 예상 기여 3개
- 이 결정을 뒤집으려면 어떤 증거가 필요한지
```

## 단계 2 — 문헌 수집과 위키화

**① 검색어 만들기 (DB별)**
```
<연구 질문> 으로 문헌을 찾으려고 해. 아래 4곳 각각에 넣을 검색식을 만들어 줘.
- PubMed (MeSH 용어 포함)
- Google Scholar
- RISS / KCI (국문)
- arXiv (영문)
각 검색식에 왜 그 용어를 넣었는지 한 줄, 예상 결과 수 범위를 함께 적어줘.
```

**② PDF를 위키에 넣기** (paper-wiki 설치 시, 사람이 하는 일)
```
1) Claude Code에 "paper wiki 열어줘" → 브라우저 화면
2) [새 논문]에 PDF를 끌어다 놓기 (여러 편 동시 가능)
3) "바로 정리" 또는 "학습하며 정리"(영어 원문·한국어 번역·나란히) 선택
4) 수 분~십여 분 뒤 [검토하기] → 인용 문장과 인용된 문헌을 원문과 대조 → [승인]
※ 검토·승인 전에는 위키에 아무것도 들어가지 않습니다. 이게 환각 방지 장치입니다.
```

**③ 주제별 종합 (나열식 리뷰 탈출)**
```
02_notes/ 의 문헌 노트를 읽고, <연구 질문> 기준으로 주제 4~5개로 묶어 줘.
각 주제마다:
- 이 주제에서 합의된 것 1~2문장
- 서로 충돌하는 연구와 그 이유
- 아직 비어 있는 부분
표로 만들지 말고 문단으로 써 줘. 인용은 노트에 있는 (저자 연도)만 사용해.
```

**④ 인용키 고정 (Zotero)**
```
Zotero에서 이 프로젝트에 쓸 컬렉션을 05_refs/refs.bib 로 내보내려고 해.
1) Better BibTeX로 인용키를 "저자연도" 형식으로 고정하는 절차를 단계별로 알려줘
2) 내보낼 때 체크할 옵션
3) 내보낸 뒤 refs.bib 에서 중복·깨진 항목을 찾는 방법
화면에 보이는 메뉴 이름 그대로 적어줘.
```

## 단계 3 — 실험·분석 정리

**① 분석 계획을 먼저**
```
내 데이터는 <무엇: 예> 설문 320건, 변수: 만족도(5점), 사용기간(개월), 직군(3분류)> 이야.
연구 질문에 답하기 위한 분석 순서를 짜 줘.
- 각 단계: 무엇을 / 왜 / 어떤 검정 / 결과가 나쁠 때 대안
- 표본 크기·정규성 가정을 확인할 항목
- 아직 코드는 쓰지 말고 계획만. 내 승인 후에 코드를 써.
```

**② 재현 가능한 스크립트**
```
승인한 계획대로 Python(pandas + statsmodels) 분석 스크립트를 만들어 줘.
- 파일: 03_draft/analysis/01_describe.py, 02_test.py
- 각 스크립트 맨 위에 "이 스크립트가 답하는 질문"을 주석으로
- 결과는 results/ 폴더에 CSV와 그림(PNG 300dpi)으로 저장
- 난수·경로는 상단에서 한 번만 정의
- 실행 방법을 마지막에 한 줄로 알려줘
```

**③ 결과 표·그림**
```
results/ 의 CSV를 읽고 논문용 표 2개와 그림 2개를 만들어 줘.
- 표: 변수별 기술통계 / 주요 검정 결과 (p값, 효과크기, 95% CI 포함)
- 그림: 04_figures/ 에 PNG 300dpi, 흑백으로 인쇄해도 구분되게
- 각 표·그림 아래에 "이것이 보여주는 것 1문장"을 캡션 후보로
- 통계적으로 유의하지 않은 결과도 빼지 말고 표시해
```

**④ 결과 해석 점검**
```
results/ 를 보고, 내가 쓰려는 다음 주장이 데이터로 뒷받침되는지 판정해 줘:
"<주장 문장>"
- 뒷받침됨 / 부분적으로만 / 뒷받침 안 됨 중 하나
- 근거가 되는 수치를 정확히 인용
- 과장된 표현이 있으면 더 정확한 문장으로 고쳐 줘
```

## 단계 4 — IMRAD 초안과 인용 삽입 (근거 제약 프롬프트)

> 핵심 규칙: **재료를 먼저 주고, 그 재료 밖으로 나가지 못하게 한다.**

**① 절 단위 뼈대**
```
03_draft/00_protocol.md 를 읽고 IMRAD 뼈대를 만들어 줘.
- 각 절마다 "이 절이 증명해야 하는 주장" 2~3개
- 각 주장마다 근거로 쓸 문헌(02_notes/ 에 있는 것만) 또는 "내 데이터"
- 아직 문장은 쓰지 말고 뼈대만. 내가 승인하면 절 하나씩 쓰자.
```

**② 근거 제약 집필 (가장 중요한 프롬프트)**
```
[역할] 너는 내 논문의 특정 절을 쓰는 조수다.
[근거] 아래 발췌문(출처 표기 포함)만 사용한다:
  - (Kim 2024, DOI:10.xxxx/yyyy) "……발췌 원문……"
  - (Lee 2023, DOI:10.zzzz/wwww) "……발췌 원문……"
[규칙]
  1. 위 발췌 밖의 사실·수치·인용은 만들지 마라.
  2. 근거가 부족한 문장은 [근거 필요]로 표시하라.
  3. 각 주장 끝에 사용한 출처를 (저자 연도) 형식으로 붙여라.
  4. 쪽수를 모르면 쪽수를 쓰지 마라.
[작업] 위 규칙으로 "<절 이름>" 2문단을 작성하라.
```

**③ 문체 맞추기 (국문)**
```
이 절을 국문 학위논문 문체로 다듬어 줘. 조건:
- "~이다" 체, 1인칭 최소화, 감정적 형용사 금지
- 문장 길이 40자 안팎으로 끊기
- 전문용어는 첫 등장 시 영문 병기
- 의미를 바꾸지 말 것. 바꾼 문장은 목록으로 따로 보여 줘.
```

**④ 문체 맞추기 (영문 저널)**
```
<저널명> 투고용 영문으로 다듬어 줘.
- 목표 저널 논문 2편의 문체를 흉내 내되, 문장은 내 것으로 유지
- hedging(주장 강도)은 근거 수준에 맞춰 조절: 강한 근거=단정, 약한 근거=may/suggest
- 수동태 남용 금지
- 수정 전/후를 표로 보여 줘
```

## 단계 5 — 인용 검증·교정·리뷰 대응

**① 인용 전수 대조 (필수)**
```
05_refs/refs.bib 와 03_draft/ 의 원고를 대조해 줘.
1) 원고에 있는 \cite{} / (저자 연도) 중 bib에 없는 것 → 표로
2) bib에 있는데 원고에서 한 번도 안 쓴 것 → 목록
3) 제목·저자·연도가 bib와 본문에서 어긋나는 것 → 표로
4) DOI가 비었거나 형식이 깨진 항목 → 목록
고치지는 말고 보고만 해 줘.
```

**② DOI 실존 확인**
```
위 목록의 DOI를 하나씩 열어 실제 논문이 맞는지 확인해 줘.
- 확인됨 / 메타데이터 불일치(무엇이 다른지) / 존재하지 않음
- 존재하지 않는 항목은 어떤 문장에서 쓰였는지 찾아 함께 표시
※ 확인 안 된 인용은 원고에서 [인용 미확인] 으로 바꿔 줘.
```

**③ 쪽수·원문 대조**
```
아래 인용이 실제 어느 쪽 어느 문장인지 01_papers/ 의 PDF에서 찾아 줘.
찾으면 "파일명, p.NN, 원문 문장" 형식으로. 못 찾으면 "못 찾음"이라고만.
인용: "<문장>"
```

**④ AI 흔적 지우기 (윤문)**
```
03_draft/ 의 이 절을 윤문해 줘.
- 없애야 할 것: 과장된 의미 부여, 홍보성 어조, 3항 나열 남발,
  "매우/다양한/중요한" 같은 군더더기, 모호한 귀속("연구자들은 ~라고 한다")
- 유지해야 할 것: 숫자, 고유명사, 인용, 논리 순서
- 수정 전/후 diff 를 보여 주고, 내가 승인한 문장만 반영해
```

**⑤ 모의 심사**
```
너는 <저널명/학회명> 심사위원이다. 이 원고를 읽고 심사평을 써라.
구분해서: (A) 치명적 결함(게재 불가 사유) (B) 수정 가능한 결함 (C) 사소한 지적
각 항목에 원고의 어느 절 어느 문장인지 근거를 붙여라.
마지막에 "초록만 읽고 이 논문이 무엇을 했는지 한 문장으로 말해 봐"에 대한 답을 써서,
스토리라인이 흐릿한지 스스로 점검하게 하라.
```

**⑥ 리뷰 대응 (rebuttal)**
```
심사평을 아래 형식으로 정리해 줘 (R-A-C).
- R(Reviewer point): 심사위원 지적을 원문 인용으로
- A(Action): 우리가 실제로 바꾼 것 — 원고 어느 위치, 어떤 문장
- C(Comment): 심사위원에게 드리는 답변 2~3문장
규칙: 바꾸지 않은 지적은 "바꾸지 않았고 그 이유는 ~"로 정직하게.
과장된 감사 표현 금지. 표로 정리하고, 원고 수정은 내 승인 후에.
```

**⑦ AI 사용 고지 문구**
```
투고 저널 <이름> 의 AI 사용 고지 규정을 확인하고, 우리가 실제로 쓴 범위만 반영한
고지 문구 후보 2개를 써 줘 (Methods용 1개, Acknowledgements용 1개).
사실이 아닌 내용은 넣지 말고, 확인이 필요한 부분은 [확인 필요]로 표시해.
```

**⑧ 한글 최종 서식으로 옮기기** (기관 양식 제출용 · `hwp-mcp`/`hwpx-plugin` 설치 시)
```
03_draft/forms/ 의 기관 양식(.hwp 또는 .hwpx)을 읽고 알려줘:
1) 채워야 하는 칸(이름·학과·제목·요약 등) 목록과 현재 들어 있는 안내문
2) 서식 규칙(글꼴·줄간격·여백·분량) 요약
3) 원본은 고치지 말고 사본(03_draft/제출_사본.hwpx)을 먼저 만들어
그 다음 03_draft/ 의 원고를 이 서식에 맞춰 옮기고, 어느 문단을 어디에 넣었는지 표로 보여줘.
```
- 숫자·표·각주는 옮긴 뒤 **원본과 대조**하게 한다. 서식을 맞추려고 문장을 줄이면 `[줄임]`으로 표시하게 한다.
- 제출 전에는 **한컴오피스로 한 번 열어** 쪽 나눔과 표 넘침을 눈으로 확인하게 한다(마법사가 대신 확인할 수 없다).

---

# 8. 문제 해결

| 증상 | 원인 | 조치 |
|---|---|---|
| `python` 을 찾을 수 없음 (Windows) | PATH 미등록 | Microsoft Store에서 재설치하며 "Add to PATH" 체크, 새 창에서 재시도 |
| `paperwiki` 명령을 못 찾음 | `.venv` 경로를 안 씀 | 전체 경로로 실행 (2-A-3 참고) |
| `install.ps1` 실행 정책 오류 | PowerShell 보안 정책 | `powershell -NoProfile -ExecutionPolicy Bypass -File install.ps1 -NoLaunch` |
| `paperwiki doctor` → Claude Code `로그인 필요` | Claude Code 미로그인 | 사용자가 직접 로그인. 웹 화면의 [로그인 창 열기] 사용 |
| `paperwiki doctor` → Zotero `연결 안 됨` | 로컬 API 꺼짐 | Zotero 설정 → 고급 → 통신 허용 체크. 그래도 안 되면 Zotero 재시작 |
| `setup --list` 에 드라이브가 안 보임 | 드라이브 데스크톱 미로그인 | 구글 드라이브 앱에서 로그인 → 재실행. 없으면 "이 컴퓨터에만" 선택 |
| 웹 화면이 안 열림 | 검은 창이 닫힘 | `paperwiki open inbox` 다시 실행. 검은 창은 유지 |
| 정리가 너무 오래 걸림 | 논문 1편에 수 분~십여 분 정상 | 기다린다. 여러 편 동시에 넣으면 더 오래 걸린다 |
| `zotero-mcp` 명령 없음 | 구버전 `zotero-mcp` 패키지 설치됨 | `pip uninstall zotero-mcp` 후 `pip install zotero-mcp-server` |
| Zotero 검색 결과 0편 | 서재 비었거나 컬렉션 미지정 | Zotero에 논문이 있는지 확인, 컬렉션 이름을 지정해 다시 질문 |
| 한글 폴더명에서 오류 | 인코딩·공백 | 경로를 큰따옴표로 감싸고, 가능하면 영문 폴더명 사용 |
| `claude plugin` 명령 없음 | Claude Code 구버전 | `claude update` 로 업데이트(안 되면 설치 방식대로 재설치) 후 재시도 |
| `brew` 없음 (macOS) | Homebrew 미설치 | 공식 다운로드 페이지(`zotero.org/download`, `google.com/drive/download`)로 안내. brew 설치 스크립트는 사용자가 직접 |
| 드라이브 설치 중 암호 요구 | `google-drive`는 `.pkg` 설치 파일 | 사용자가 직접 입력. 마법사는 암호를 받지 않는다 |
| `winget` 명령 없음 | App Installer 미설치·구버전 | Microsoft Store에서 "앱 설치 관리자" 업데이트 → 새 PowerShell에서 재시도 |
| winget 설치가 UAC에서 멈춤 | 관리자 권한 요구(모든 사용자 설치) | 사용자가 "예"를 누른다. 안 되면 공식 다운로드 페이지로 대체 |
| `open -a Zotero` 가 안 됨 | 앱 이름·경로 차이 | `open -a /Applications/Zotero.app` 또는 Finder에서 직접 실행 |
| 드라이브 로그인했는데 폴더가 안 보임 | 로그인 창을 닫았거나 동기화 미설정 | 메뉴 막대·트레이에서 다시 로그인, 스트리밍/미러링 선택 확인 |
| `hwp-mcp` `✗ Failed to connect` | v0.2.0 bin 버그 또는 npx 캐시 | `claude mcp remove hwp-mcp` 후 `claude mcp add hwp-mcp -- npx -y hwp-mcp@latest` (또는 `npm cache clean --force`) |
| `hwp-mcp` 도구가 안 보임 | 세션을 안 꺼다 켰다 함 | Claude Code 세션 재시작(MCP 도구는 세션 시작 때 로드된다) |
| `npx: command not found` / ESM 에러 | Node 18 이하 | Node 20 이상 설치(§2.5) 후 새 터미널에서 재시도 |
| `hwp_engine_status`가 계속 `downloading` | rhwp 바이너리(약 30MB) 다운로드 중 또는 방화벽 | 1~2분 기다린다. 막히면 `HWP_MCP_NO_DOWNLOAD=1`로 로컬 도구만 쓰고 그 사실을 보고 |
| `hwpx-plugin` 설치 실패 | uv 미설치 | `brew install uv` / `winget install -e --id astral-sh.uv` 후 재시도 |
| 한글 문서가 안 열리거나 서식이 깨짐 | 오픈소스 엔진의 한계 | 사본에서 작업하고, 제출 전 한컴으로 열어 확인. `.hwp`는 `.hwpx` 사본으로 바꿔 작업 |
| arXiv 서버 응답 없음 | 요청 한도(3초에 1회) | 1분 뒤 재시도, 검색어를 좁힌다 |
| 토큰/사용량 초과 | 구독 한도 | "6시 이후 다시" 같은 안내가 뜨면 그날은 중단. Max 플랜이 아니면 긴 작업은 나눠서 |

---

# 9. 라이선스·윤리 고지 (사용자에게 반드시 읽어 줄 것)

## 9.1 도구별 라이선스

| 도구 | 라이선스 | 상업적 이용 |
|---|---|---|
| **paper-wiki** | **PolyForm Noncommercial 1.0.0** | ❌ **불가** (개인·비영리 연구만) |
| zotero-mcp (`zotero-mcp-server`) | MIT | ✅ 가능 |
| arxiv-mcp-server | Apache-2.0 | ✅ 가능 |
| superpower-writing | MIT | ✅ 가능 |
| paper-qa (PaperQA2) | Apache-2.0 | ✅ 가능 |
| **hwp-mcp** | MIT | ✅ 가능 |
| python-hwpx-automation (`hwpx-plugin`) | Apache-2.0 | ✅ 가능 |
| Better BibTeX | MIT | ✅ 가능 |
| Zotero 본체 | AGPL-3.0 | 도구로 사용은 자유 |

> `paper-wiki`를 상업적 결과물에 쓰면 라이선스 위반이다. 회사 보고서·컨설팅 납품·유료 강의 자료에 쓰려면 `paper-wiki` 폴더와 그 산출물을 쓰지 않는다.

## 9.2 윤리 4원칙

| 원칙 | 내용 |
|---|---|
| **저자성** | AI는 저자가 될 수 없다(ICMJE·COPE·Elsevier·Springer Nature·Wiley 공통). AI는 도구이며 모든 내용의 책임은 사람 저자에게 있다. |
| **독창성** | 연구 질문·방법·해석의 핵심은 본인 것이어야 한다. AI가 아이디어를 대신 만들면 학위의 본질이 훼손된다. |
| **투명성** | AI 사용을 숨기지 않는다. 저널·기관 규정에 따라 Methods 또는 Acknowledgements에 도구명·용도를 적는다. |
| **검증** | AI 출력의 모든 사실·인용·수치를 본인이 검증한다. 검증하지 않은 인용은 논문 부정으로 이어진다. |

## 9.3 제출 전 반드시 확인

- [ ] 소속 대학원·학회의 **생성형 AI 사용 지침** (매년 바뀐다)
- [ ] 지도교수와의 사전 합의 (어디까지 도구를 쓰는지)
- [ ] 투고 저널의 AI 고지 규정
- [ ] IRB 승인 데이터·미공개 데이터를 외부 AI에 올리지 않았는지
- [ ] **모든 인용의 원문 확인** (DOI·쪽수·문장)
- [ ] 표절 검사 (Paperpal·Turnitin·카피킬러 등 기관이 쓰는 도구)

---

# 10. 마무리 — 사용자에게 이렇게 정리해 준다

설치가 끝나면 아래 형식으로 **한 장 요약**을 보여주고 `paper-setup-log.md`에도 저장한다.

```
[설치 완료 요약]

■ 지금 쓸 수 있는 것
- 논문 폴더: <전체 경로>
- paper-wiki 웹 화면: "paper wiki 열어줘" 로 열기 (또는 paperwiki open inbox)
- Zotero 앱: <자동 설치·로그인 완료 / 나중에>
- 구글 드라이브: <자동 설치·로그인 완료 / 이 컴퓨터에만>
- Zotero 서재 연결: <연결됨 / 나중에>
- arXiv 검색: <설치됨 / 안 함>
- 한글 문서: <hwp-mcp / hwpx-plugin / 안 함>
- 프로젝트 규칙: <경로>/CLAUDE.md

■ 설치 직후 할 일 3가지
1) 01_papers/ 에 논문 PDF 5편 넣기
2) "paper wiki 열어줘" → PDF 넣고 [승인]까지 해 보기
3) 7장 단계 1의 ① 연구 공백 찾기 프롬프트 실행

■ 기억할 3원칙
근거 우선 / 사람이 최종 판단 / 기록·재현

■ 주의
- paper-wiki는 비영리만 (PolyForm Noncommercial 1.0.0)
- 한글 원본 양식은 사본으로만 고치고, 제출 전 한컴으로 열어 확인
- 인용은 반드시 원문·DOI로 확인
- AI는 저자가 될 수 없음
```

**그리고 마지막으로 이 파일(마법사 문서)을 논문 폴더에 복사해 둔다.** 나중에 다시 세팅하거나 다른 사람에게 줄 때 쓴다.

```bash
cp <이 마법사 파일 경로> paper-project/00_setup-wizard.md
```

---

# 부록 A. 상용 서비스 비교 (설치 전에 알아 두면 좋은 것)

> 2026년 11~12월 각 사 공식 가격 페이지 기준. 가격은 자주 바뀌므로 결제 전에 확인한다.
> **이 마법사는 아래 유료 서비스를 설치하지 않는다.** 필요하면 사용자가 직접 가입한다.

## A-1. 문헌 탐색·근거 요약

| 서비스 | 핵심 용도 | 무료 | 유료(목록가) | 논문 단계 |
|---|---|---|---|---|
| **Elicit** | 연구 질문으로 논문 찾고 표본·방법·결과를 **표로 추출** | 검색·요약·PDF 채팅 무제한, Research Agent/Report 제한 | Academic Plus 월 $11(연 $132) / 월 $19, Pro $49/월 | 1·2단계 (탐색·추출) |
| **Consensus** | "X가 Y를 개선하나?" 같은 **예/아니오 질문에 근거 종합**, Consensus Meter | 기본 검색, Pro 메시지 월 10회, Deep 리뷰 월 3회 | Pro $20/월·$144/년, Deep $65/월·$540/년 | 1단계 (빠른 증거 확인) |
| **Scite** | 인용문이 **지지/반박/언급** 중 무엇인지 분류(Smart Citations, 16억 건) | 공개 데이터 열람, **MCP 크레딧은 유료부터** | Basic $20/월·$240/년, Pro $50/월·$600/년 | 2·5단계 (문헌 위상 판정) |
| **SciSpace** | PDF와 **대화하며 읽기**, 수식·표 해설, 다중 논문 비교 | Basic 월 100 Agent 크레딧 (개별 도구는 무관) | Premium $12/월(연)·$20/월 | 2단계 (정독) |
| **Semantic Scholar** | 무료 학술 그래프(2억 편 이상), 인용 관계·추천 | **완전 무료**, API 키 선택 | 없음 | 2단계 (네트워크 탐색) |
| **NotebookLM** | 내가 올린 자료 **안에서만** 답하는 노트, 오디오 개요 | 100개 노트북·노트북당 50개 소스 | Google AI Plus $4.99/월~, Pro $19.99/월~ | 2·4단계 (종합) |

## A-2. 집필·교정

| 서비스 | 핵심 용도 | 무료 | 유료(목록가) | 주의 |
|---|---|---|---|---|
| **Jenni AI** | 문장 자동완성 + 인용 삽입(APA/MLA/Chicago/IEEE) | 자동완성 하루 10회, PDF 10개 | Plus $12/월(연), Pro $29/월(연) | 매끄러운 문장이 **생각 없는 문장**을 만들 위험 |
| **Paperpal** | 투고 직전 **언어·표절·참고문헌 점검**, Word/Overleaf 연동 | 문법 200회/월, 표절 7,000단어/월 | Prime $25/월·$144/년, Pro $59/월 | 가격 변동이 잦다. 결제 화면에서 확인 |
| **Writefull** | **Overleaf 안에서** 학술 언어 피드백, TeXGPT | 일일 할당량 | Premium 약 $12.5/월(연 $150) | Overleaf AI에 통합되어 있다 |
| **Overleaf (+AI)** | LaTeX 편집 + AI(에러 수정·표/수식 생성·인용 검토) | 무료 플랜 AI 기본 할당량(AI Assistant 제외) | Student/Standard/Pro | Citation Reviewer는 Dimensions 기반이라 **가짜 인용 위험이 낮다** |
| **Grammarly** | 일반 문법·톤 | 무료 | Pro 월 $12(연) | 학술 문체에는 약하다 |

## A-3. 어떤 조합이 현실적인가

| 예산 | 추천 조합 |
|---|---|
| **0원** | Zotero + (paper-wiki 또는 이 마법사의 폴더) + Claude Code(구독) + Semantic Scholar + NotebookLM 무료 |
| 월 1~2만 원 | 위 + Elicit Academic Plus(월 $11) — 문헌 추출 표가 필요한 경우 |
| 투고 직전 | 위 + Paperpal Prime 1개월만 — 언어·표절·참고문헌 최종 점검 |

---

# 부록 B. 오픈소스 & Claude Code/MCP 생태계 비교

> 2026-12-04 기준 GitHub에서 직접 확인한 저장소. 별점은 그날 값이다.

## B-1. 이 마법사가 실제로 설치하는 것

| 도구 | 저장소 | 라이선스 | 별 | 무엇을 하나 | 한 줄 평가 |
|---|---|---|---|---|---|
| **paper-wiki** | `keras9496/paper-wiki` | **PolyForm Noncommercial 1.0.0** | 16 | 읽은 논문의 **인용 문장 + 인용된 문헌**을 키워드별 위키로 축적. 웹 화면에서 PDF 드래그 → 검토 → 승인. DOI로 서지 확인 | 환각 방지가 **구조에 박혀 있다**(승인 전 위키 반영 없음). 단, **비영리만** |
| **zotero-mcp** | `54yyyu/zotero-mcp` (`zotero-mcp-server`) | MIT | 6,223 | Zotero 서재를 AI에 연결: 제목/저자/태그/전문/의미 검색, PDF 쪽 범위 읽기, BibTeX, 하이라이트·주석, DOI로 논문 추가 | 사실상 표준. Claude Code엔 **`install-skill`**(98토큰)이 MCP 서버(7,752토큰)보다 유리 |
| **arxiv-mcp-server** | `blazickjp/arxiv-mcp-server` | Apache-2.0 | 3,281 | arXiv 검색·다운로드, **원문 LaTeX를 절 단위로 읽기**, BibTeX 내보내기, 인용 그래프, 주제 알림 | arXiv엔 공식 MCP가 없다. 이공계면 거의 필수 |
| **superpower-writing** | `SipengXie2024/superpower-writing` | MIT | 2 | Claude Code 플러그인: FINER 점수화 → IMRAD 주장 명세 → **claim-first 집필** → 인용 전수 검증 → 윤문 → rebuttal | 규율이 강하다. 단 **CS/시스템/ML/HCI 단일저자** 범위이고, 사람이 다듬는 전제 |
| **hwp-mcp** (선택) | `treesoop/hwp-mcp` | MIT | 114 | 한글(`.hwp`/`.hwpx`) 읽기·텍스트 수정·템플릿 채우기·새 문서 생성. **`rhwp` WASM 엔진**이라 한컴오피스 없이 macOS(Apple Silicon 포함)·Windows·Linux 모두 동작. 기본 51도구(최대 220) | 기관 양식 제출이면 거의 필수. Node 20+, `.hwp` 쓰기도 엔진 도구로 된다 |
| **hwpx-plugin** (선택, `python-hwpx-automation`) | `airmang/python-hwpx-automation` | Apache-2.0 | 71 | Markdown↔HWPX 변환, 이름표로 양식 칸 채우기, 메일머지, 서식 규칙 검사(`hwpx-check-format`), PNG·HTML 미리보기. Claude Code·Codex 플러그인 제공 | 보고서·공문 서식 자동화에 강하다. Python 3.10+·uv 필요. hwp-mcp와는 **둘 중 하나만** |

## B-2. 알아 두면 좋은 나머지

| 도구 | 저장소 | 라이선스 | 별 | 무엇을 하나 |
|---|---|---|---|---|
| **paper-search-mcp** | `openags/paper-search-mcp` | 확인 필요 | — | 40+ 소스(PubMed·bioRxiv·Semantic Scholar·Crossref·OpenAlex·DBLP·CORE·SSRN·Scopus 등)를 한 서버에서. 도구 71개 |
| **scholar-search-mcp** | `silung/scholar-search-mcp` | 확인 필요 | — | Semantic Scholar + arXiv 통합 검색, 인용·참조·저자 그래프, arXiv LaTeX 소스 다운로드 |
| **Asta (Semantic Scholar)** | Ai2 공식 원격 MCP `https://asta-tools.allen.ai/mcp/v1` | 서비스 | — | 2.25억 편 + 24억 인용 엣지. 키 없이도 응답, 키 있으면 한도 상향 |
| **PaperQA2 (paper-qa)** | `Future-House/paper-qa` | Apache-2.0 | 9,738 | 내 PDF 더미에 고정밀 RAG, **쪽수 인용** 포함 답변, 모순 탐지 |
| **Better BibTeX** | `retorquere/zotero-better-bibtex` | MIT | 7,345 | Zotero 인용키 고정·자동 생성, LaTeX 내보내기 정확도. **Zotero 8부터 인용키가 네이티브 필드**로 바뀜 |
| **Overleaf + Git** | Overleaf 기능 | — | — | Claude Code가 `.tex`를 직접 편집 → git push → Overleaf에 반영. 공동 편집과 병행 |

## B-3. 조합 추천

| 상황 | 조합 |
|---|---|
| **이공계·LaTeX·수식 많음** | paper-wiki + zotero-mcp + arxiv-mcp-server + superpower-writing |
| **인문·사회·국문 학위논문** | paper-wiki + zotero-mcp + Word/한글. superpower-writing은 불필요(LaTeX 전제) |
| **한글 기관 양식(.hwp/.hwpx) 제출** | 위 조합 + `hwp-mcp` (양식·서식 작업이 많으면 `hwpx-plugin`으로 대체) |
| **macOS인데 `.hwp` 작업이 많음** | `hwp-mcp` 하나면 해결된다. 한컴오피스 없이 macOS에서 직접 읽고 고친다 |
| **의학·보건** | zotero-mcp + PubMed 계열 검색 + Paperpal(투고 직전). arXiv는 불필요 |
| **상업적 결과물** | zotero-mcp만 + 직접 폴더·노트 (paper-wiki 제외) |
| **컴퓨터가 약함** | paper-wiki + zotero-mcp 두 개만. 나머지는 나중에 |

---

# 부록 C. 커뮤니티 실전 팁 (검증된 것만)

## C-1. 환각 방지 — 실제로 통하는 순서

1. **재료를 먼저 준다.** "이 주제로 써 줘"는 환각을 부른다. PDF·발췌·bib 파일을 주고 "이 밖으로 나가지 마라"고 못 박는다.
2. **BibTeX 제약을 건다.** "`refs.bib` 에 있는 문헌만 인용하라" — 환각 인용을 원천 차단하는 가장 확실한 방법.
3. **DOI로 기계 검증한다.** CrossRef·OpenAlex API로 제목·저자·연도가 하나라도 어긋나면 그 인용은 폐기.
4. **쪽수까지 확인한다.** paper-wiki와 PaperQA2가 쪽수를 붙이는 이유다. 쪽수를 못 대는 인용은 확인되지 않은 인용이다.
5. **다른 눈으로 검증한다.** superpower-writing은 초안을 쓴 주체와 다른 검토자가 인용을 확인하도록 설계돼 있다(자기 검증 편향 차단).

## C-2. 문헌 리뷰가 나열식이 되지 않으려면

- 20편이 넘으면 "논문별 요약"이 아니라 **"주제별·쟁점별 종합"** 을 요청한다.
- **논문 × 주제 매트릭스**를 먼저 채우고, 주제마다 한 문단씩 "비교"로 쓴다.
- "합의된 것 / 충돌하는 것 / 아직 빈 것" 3분류로 쓰면 연구 공백이 저절로 드러난다.
- 체계적 문헌고찰이면 **PRISMA 흐름도** 기준으로 스크리닝 과정을 기록한다(ASReview 같은 스크리닝 보조 OSS도 있다).

## C-3. 도구 조합에 대한 커뮤니티 의견

- **Zotero + Obsidian + Claude Code** 조합이 반복적으로 언급된다. Zotero는 원문·메타데이터, Obsidian은 카드형 정제 노트, Claude Code는 그 위에서 질의·집필. (국내 유튜브·블로그 다수, POSTECH 연구자 세미나 자료도 같은 구조)
- **Claude Code + zotero-mcp + 서브에이전트**(문헌 찾기 / 인용 검증 / 집필 계획)를 쓰는 사례가 커뮤니티에 있다. 다만 "서브에이전트를 끝까지 유지하기 어렵다"는 솔직한 후기도 함께 있다.
- **Word(.docx) 자동 생성은 실패율이 높다.** 마크다운으로 쓰고 마지막에 변환하는 편이 안정적이다.
- **토큰 한도**가 실제 병목이다. 긴 작업은 잘게 나누고, 절 단위로 파일을 만든다.

## C-4. 흔한 실패와 대응

| 실패 | 왜 | 대응 |
|---|---|---|
| AI가 만든 참고문헌이 실존하지 않음 | LLM은 그럴듯한 서지를 생성한다 | bib 제약 + DOI 대조 + 원문 쪽수 |
| 윤문했더니 숫자·인용이 바뀜 | 문장 다듬기가 내용을 건드린다 | 윤문 후 diff 확인, 숫자·고유명사 보존 명시 |
| 요약만 읽고 원문을 안 읽음 | 방법·한계·맥락을 놓친다 | 핵심 10~15편은 방법·결과·한계를 직접 읽는다 |
| 리뷰가 논문 요약 나열 | 구조 없이 시킨 탓 | 주제 매트릭스 → 비교 문단 |
| AI 티가 나서 의심받음 | 획일적 문체·과장 | 별도 de-AI 윤문 단계 + 본인 문장으로 재작성 |
| 데이터 유출 | 미공개·IRB 데이터를 외부 API로 | 민감 데이터는 요약·합성으로 대체 |

---

# 부록 F. 2026-12-07 추가 — 읽기·RQ/가설·선행연구·리뷰 답변 프롬프트

> 이 부록은 2026-12-07에 추가되었습니다. 기존 마법사가 설치한 환경 위에서 바로 쓸 수 있는 프롬프트만 모았습니다.

## F-1. 논문 읽기 20분 루틴

```txt
01_papers/의 XXXX.pdf를 읽고 아래를 정리해 줘.
1) 이 논문이 답하려는 질문 1문장
2) novelty — 기존 연구와 무엇이 다른가
3) 방법·결과·한계 각 3문장
4) 심사자들이 왜 게재 승인했는지 — novelty/originality와 technical soundness·completeness·reliability 관점
5) 내 연구에 인용할 수 있는 문장 1개 (쪽수 포함)
원문에 없는 내용은 [확인 필요]로 표시해.
```

## F-2. RQ와 가설 점검

```txt
내 연구 질문 후보: [ ... ]
1) 이 문장이 의문문인지 평서문인지 판별해 줘.
2) RQ라면 가설로 바꿀 수 있는 형태인지, 가설이라면 어떤 RQ에서 나왔는지 설명해 줘.
3) 질문 → 가설 → 변수 → 방법이 일관되게 연결되는지 표로 점검해 줘.
4) 빠진 변수나 측정 방법이 있으면 지적해 줘.
```

## F-3. 선행연구 분류

```txt
02_notes/의 문헌 노트를 읽고,
1) 논문들을 관점·변수·방법론별로 묶어 표로 분류해 줘.
2) "무엇은 많이 연구되었고, 무엇은 덜 연구되었는가"를 3문장으로 써 줘.
3) Research Gap 후보 3개와, 각 Gap이 왜 중요한 결핍인지("이 연구를 안 하면 생기는 피해")를 써 줘.
4) 각 논문에서 내가 인용할 수 있는 요약 문장 1개씩 뽑아 줘.
```

## F-4. 리뷰어 답변

```txt
업로드한 PDF XXXX.pdf는 [저널]에 제출한 논문입니다. 1차 심사 후 아래 지적 A를 받았습니다.
지적 A: [영문 그대로]
1) 이 지적이 정확히 무엇을 요구하는지 한국어로 풀어 줘.
2) 영어 답변서 초안을 써 줘. 정중하고, 무엇을 어떻게 고쳤는지 근거와 함께.
3) 원고에서 고칠 위치와 수정 계획을 표로 정리해 줘.
4) 추가 실험이 필요한 지적인지, 문장 수정으로 충분한지 판단해 줘.
```

## F-5. 참고문헌 인덱싱

```txt
05_refs/refs.bib와 02_notes/를 대조해서, 각 논문마다 아래 4개를 채워 줘.
1) 연구 질문 1문장
2) 주요 개념/변수 3~5개
3) 내 연구에 쓸 수 있는가 (정당화/비판/보완)
4) 인용할 수 있는 요약 문장 1개
빈칸은 [확인 필요]로 남기고, 지어내지 마.
```

## F-6. 영문 표현 참고

- 서론 표현 10개: `Recent studies have shown that...`, `Despite extensive research on..., little attention has been paid to...`, `To address this gap, this study aims to...` 등. 전체 목록은 노션 가이드 부록 A-4에 있습니다.
- 표현은 틀입니다. 내 변수와 맥락으로 바꿔 쓰고, 저널 스타일을 확인하세요.

---

*이 문서는 2026-12-04에 작성되었고, 2026-12-07에 부록 F(읽기·RQ/가설·선행연구·리뷰 답변 프롬프트)를 추가했습니다. 각 도구의 설치 명령과 가격은 바뀔 수 있으니, 설치 시점에 README와 공식 가격 페이지를 확인하세요.*

*라이선스: 이 문서는 MIT License로 공개할 수 있습니다. 문서가 설치를 안내하는 제3자 도구(paper-wiki, zotero-mcp, arxiv-mcp-server, superpower-writing, hwp-mcp, python-hwpx-automation, Zotero, Google Drive 등)는 각자의 라이선스를 따릅니다. 자세한 내용은 `THIRD_PARTY.md`를 보세요.*
