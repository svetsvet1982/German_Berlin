# «Der Unterhändler» 48화 전체 일관성 점검 보고서 (읽기 전용)

대상: `외교관_시리즈/_원고/p1_e01 … p4_e12.txt`, `시리즈_기획서.md`, 연속성 노트 3종
방법: 스크립트로 전수 검사(요일·날짜, @preview↔다음 화 제목, 화자 쌍별 du/Sie, 숫자·시각·금액, 이름 표기, @cast, @history 반복 항목). 그 뒤 의심 줄은 직접 읽어 확인했다. 줄 번호는 점검 시점 기준이다. 다른 편집자가 같은 파일을 고치고 있으므로 수정할 때는 인용문으로 위치를 찾을 것.

요약: **높음 2 · 중간 5 · 낮음 11 = 18건**

---

## 높음

### H1. 4-12에서 팔크가 아버지에게 Sie를 씀 (du 관계가 깨짐)
- `p4_e12.txt:299` FALK: «**Sie haben Ihren Teil** bezahlt, Vater. In einer Kirche, an einem Grab und an dem Oktoberabend, an dem ich **Ihnen** Sedovs Antwort gebracht habe.»
- 왜 문제인가: 기획서와 모든 화의 @note, 1-4부터 4-12까지의 대사에서 Falk↔Georg는 변함없이 du다. 바로 앞의 297행에서도 Georg는 «dir/du»를 쓴다. 한국어 대역(«아버지는 아버지 몫을 치르셨어요»)은 원래 존댓말이라 독일어만 어긋난다.
- 수정(`p4_e12.txt:299`): «**Du hast deinen Teil** bezahlt, Vater. In einer Kirche, an einem Grab und an dem Oktoberabend, an dem ich **dir** Sedovs Antwort gebracht habe.» 한국어 300행은 그대로 둔다.

### H2. Georg의 헬싱키 근무 시기가 서로 맞지 않음 (1부·3부 ↔ 4부)
- 1979년에 헬싱키로 부임했다는 설정:
  - `p1_e12.txt:291` GEORG: «Ich habe in dem Jahr [1979] vieles unterschrieben. **Zuerst den Vertrag für Helsinki, dann das hier.** Ohne das zweite hätte es das erste nicht gegeben.»
  - 연속성 노트(1-2부 전체 207행, 3부 전체 287행): «헬싱키 부임 계약과 같은 해(1979)».
- 1975년에는 베를린 본부에 있었다는 설정:
  - `p3_e08.txt:203` FALK: «**Du warst 1975 im Ministerium.** Was habt ihr gedacht, als Honecker in Helsinki unterschrieben hat?»
  - `p3_e08.txt:205` GEORG: «Wir haben Sekt getrunken, Rotkäppchen, **im Flur der Abteilung**.»
- 1974–1979년에 헬싱키에 있었다는 설정(4부):
  - `p4_e10.txt:105` FALK: «Mein Vater war damals [1975] **Attaché an der DDR-Botschaft in Helsinki**.»
  - `p4_e10.txt:223` FALK: «Mein Vater stand irgendwo hinten in der DDR-Delegation und trug Mappen.» (1975년 핀란디아 홀)
  - `p4_e10.txt:225` MIRA: «Georg Falk, Attaché, Botschaft der DDR, **1974 bis 1979**.»
  - `p4_e03.txt:172` 음반 안쪽 글씨 «G., Helsinki 1975»(노트 366행). `p4_e03.txt:178` GEORG: «November sechsundsiebzig. Ich war **auf Heimaturlaub** in Leipzig.»
- 왜 문제인가: 같은 인물의 경력이 세 가지로 갈린다. 4부가 헬싱키 1974–79년을 근거로 Supo 파일과 Heimaturlaub까지 쌓았기 때문에 1부와 3부를 고치는 쪽이 가장 적게 바뀐다.
- 수정 제안:
  1. `p1_e12.txt:291`을 «Ja. Ich habe in dem Jahr vieles unterschrieben. **Zuerst den Antrag auf einen neuen Dienstpass, dann das hier.** Ohne das zweite hätte es das erste nicht gegeben. So war das mit dem Reisen, Konstantin.»로 바꾸고, 292행 한국어도 같이 고친다(«그해엔 서명할 게 많았다. 먼저 새 관용 여권 신청서, 그다음 이거. …»).
  2. `p3_e08.txt:203`은 «Du warst 1975 **in Helsinki, an der Botschaft**.»로 바꾼다(한국어 «1975년에 외무부에 계셨잖아요» → «1975년에 헬싱키 대사관에 계셨잖아요»). 205행은 «… Rotkäppchen, **in der Botschaft**.»로 바꾼다(한국어 «과 복도에서» → «대사관에서»).
  3. 연속성 노트의 «헬싱키 부임과 같은 해(1979)»를 «헬싱키 근무 1974–79, 귀국한 해(1979)에 서약»으로 고친다.

---

## 중간

### M1. 팔크가 아버지에게 쓰는 한국어 말투: 1-4·1-5만 반말
- `p1_e04.txt:179` «…**아빠? 나야.** 아니, 별일 없어. 그런데 혹시 … 들어 본 적 **있어**?», 183행 «그냥 손님 명단에 있는 이름**이야**. 신경 쓰지 **마**.»
- `p1_e05.txt:306` «…**아빠? 나야.**», 310행 «… 엘리자베트한테 전화**했지**. … 모른다고 **했잖아**.», 314행 «… 어떻게 **알았어**?», 318행 «무슨 옛날 일, **아빠**?»
- 왜 문제인가: 1-11·1-12·4-3·4-11·4-12의 @note는 «팔크는 아버지에게 존댓말»이라고 적었다. 1-11부터 4-12까지의 실제 대역도 모두 «아버지, …요»다(예: `p1_e11` «아무도 안 죽었어요, 아버지»). 2-2 @note는 «편한 존댓말»이다. 1-4와 1-5만 반말에 «아빠»를 쓴다.
- 수정: 1-4의 179·183행, 1-5의 306·310·314·318행을 편한 존댓말로 바꾼다. 예: «…아버지? 저예요. 아니요, 별일 없어요. 그런데 혹시 빅토르 세도프라는 이름 들어 보셨어요?» / «무슨 옛날 일이요, 아버지?». 독일어 «Papa»는 그대로 둬도 된다.

### M2. Jan 성의 한국어 표기가 둘로 갈림: 오스트롭스키(12회) / 오스트로프스키(101회)
- «오스트롭스키»가 나오는 곳: `p3_e10:274`, `p3_e11:70,138,256`, `p3_e12:87`, `p4_e01:37,77,83,143,163,325`, `p4_e02:203`.
- 수정: 위 12곳을 모두 «오스트로프스키»로 통일한다.

### M3. Winter의 한국어 표기: 윈터(2회) / 빈터(189회)
- `p1_e02.txt:194` «**윈터** 박사님에 대해…», `p1_e06.txt:308` «**윈터** 박사가 결재했어요».
- 수정: 두 곳을 «빈터»로 바꾼다.

### M4. «Greve Energie»의 한국어 표기: 그레베 에네르기(4회, 2-9·3-2) / 그레베 에너지(6회, 1-6·1-7·3-5·3-6·4-7)
- 예: `p3_e02.txt:261` «… **그레베 에네르기**가 돈을 낸 만찬».
- 수정: 2-9와 3-2의 «그레베 에네르기»를 «그레베 에너지»로 통일한다(반대 방향으로 통일해도 되지만 한쪽으로만).

### M5. Zieliński의 한국어 표기: 질린스키(1-3) / 지엘린스키(4-9·4-10)
- `p1_e03.txt:72` «제 비서실장 **질린스키** 씨입니다» ↔ `p4_e09`, `p4_e10` «지엘린스키».
- 수정: 한쪽으로 통일한다. 폴란드어 발음으로는 «지엘린스키»가 더 가깝다. 4-5에 Zieliński가 직접 등장하므로 그 화의 한국어 표기도 함께 확인할 것.

---

## 낮음

### L1. Claire «5월 29일 이후로 Claire라고 부르지 않았다» ↔ 3-5에서 5/30에 부름
- `p4_e11.txt:238` CLAIRE: «Claire. So hast du mich **seit dem neunundzwanzigsten Mai** nicht mehr genannt.»
- 그런데 `p3_e05.txt:302` FALK: «Danke, Claire.»(5/30 시계의 방 회담 뒤 계단, 한국어는 반말 «고마워, 클레르»)가 있고, Claire는 «Madame Duval.»로 바로잡는다.
- 수정(가장 작게): 4-11의 238행을 «**seit Paris** nicht mehr genannt»로 바꾼다. 3-5의 실수는 의도된 장면이니 그대로 둔다.

### L2. 2-6·2-7 `@info`의 «3월 다섯째 주»는 실제로 3/31~4/4
- `p2_e06.txt` @info «2027년 3월 다섯째 주 수요일 새벽부터 금요일 밤까지», `p2_e07.txt` «3월 다섯째 주 토요일…». 실제 날짜는 3/31(수), 4/1(목, 다리), 4/2(금), 4/3~4(토~일)다. 대사(`p3_e10:225` «Am ersten April … auf der Brücke»)도 4월로 쓴다. 연속성 노트도 이 어긋남을 이미 적어 두었다.
- 수정: «2027년 3월 31일 수요일 새벽부터 4월 2일 금요일 밤까지», «2027년 4월 3일 토요일 새벽부터 4월 4일 일요일 아침까지»처럼 날짜로 쓴다. 2-8의 «여섯째 주»도 «4월 5일 월요일»로 쓰면 깔끔하다.

### L3. 4-12 `@cast`의 나이는 2027년 기준인데, 이 화는 2028년 3월 1일까지 이어짐
- 팔크는 1989년 2월(원탁회의, `p4_e05:241`)과 1989년 11월 10일(`p4_e12:261`) 둘 다 «여섯 살»이다. 그러면 1982년 11월~1983년 2월생이므로 2028년 3월에는 45세다. 그런데 @cast는 «(44)»다. Anna, Elisabeth 등도 마찬가지다.
- 수정(선택): 4-12 @cast의 나이를 빼거나 «(44→45)»처럼 적는다. 아니면 «나이는 2027년 7월 기준»이라는 주석을 하나 넣는다.

### L4. 1-9 `@preview`: «케이블을 끊은 그림자 선단 유조선 «Marisol»»
- 1-10(Hale의 사진)부터 3-5, 4-3에 이르기까지 케이블을 끊은 배는 «Akademik Sorin»이고 Marisol은 미끼였다(`p3_e05:252`).
- 수정: `p1_e09.txt` @preview를 «케이블 위를 지나간 그림자 선단 유조선 «Marisol»을 추적한다»로 바꾼다.

### L5. 1-1 `@note`의 협정 참가국 ↔ 서명국 여섯
- `p1_e01.txt` @note: «독일은 **폴란드·리투아니아·프랑스와 함께** … 협정»
- 그러나 `p2_e03:239` «alle sechs Hauptstädte», `p4_e11:276,312` «sechs Unterschriften»이고, 노트에 적힌 참가국은 독·폴·리·라·에·프다. 기획서도 «폴란드·발트 3국·프랑스».
- 수정: «폴란드·발트 3국·프랑스와 함께»로 바꾼다.

### L6. 경고가 묵은 날수: 3-3 «14일» ↔ 4-2 «13일»
- `p3_e03.txt:85` SIMKUS: «… Ihr Versprechen **vierzehn Tage** lang in einer Schublade…», 241행 «… **vierzehn Tage** hat liegen lassen».
- `p4_e02.txt:148,158` «… **dreizehn Tage** im vierten Stock». 노트도 «4층에서 13일»(5/11 서면 → 5/24 21:40)이다. 4-2의 152행을 보면 Šimkus는 5/10 통화를 그때 처음 듣는다. 따라서 3-3의 그녀는 5/10부터 셀 근거가 없다.
- 수정: 3-3의 85·241행을 «dreizehn Tage»로 바꾼다(한국어 «14일/2주» → «13일»).

### L7. 4-12 안에서 Jan의 같은 대사가 반복됨
- `p4_e12.txt:95` JAN: «Deine stehen seit dem elften Juni bei null.»과 `p4_e12.txt:291` JAN: «Du stehst seit dem elften Juni bei null …»
- 4-10의 311·315행에서 이미 정리된 설정이라 반복은 힘이 빠진다. 수정: 95행을 «Deine Liste ist abgeschlossen. Die von anderen Leuten fangen gerade erst an.»처럼 바꾸고, 결정타는 291행에 남긴다.

### L8. @history의 한국어 인명 표기: 파워스 «개리»(2-5, 2-6) / «게리»(4-12)
- 수정: `p4_e12.txt` @history «프랜시스 게리 파워스»를 «개리»로 통일한다.

### L9. 베를린 지명의 한국어 표기가 흔들림
- Chausseestraße(BND 본부): «쇼세 거리»(2-4, 3-10, 4-3, 4-9) / «샤우세 거리»(2-10, 3-7)
- Wilhelmstraße: «빌헬름 거리»(2-9, 2-10, 3-9) / «빌헬름슈트라세»(4-1, 4-6, 4-8)
- Mohrenstraße: «모렌슈트라세»(2-1) / «모렌 거리»(2-5, 2-6)
- Schiffbauerdamm: «시프바우어담»(2-8 @info) / «쉬프바우어담»(3-12, 4-1)
- 수정: 지명마다 표기를 하나로 정해 통일한다(예: 샤우세 거리, 빌헬름 거리, 모렌 거리, 쉬프바우어담).

### L10. 같은 인물의 화자 표기가 STIMME → ALDENHOVEN으로 바뀜
- STIMME(2-1~2-3, 4-2, «3월의 협박범»)와 ALDENHOVEN(4-12, «협박 전화의 목소리»)은 같은 사람이다. 정체가 드러난 뒤의 변경이라 허용할 만하지만, 학습자는 같은 사람인지 알기 어렵다.
- 수정(선택): `p4_e12.txt` @cast ALDENHOVEN 설명에 «2부·4부 2화의 STIMME»를 덧붙인다.

### L11. 연속성 노트의 오류(원고는 맞음, 노트만 고칠 것)
- 노트(요약본 38행 근처, 1-2부 전체 168행): «Elisabeth↔Jan du(**1-10부터**)». 그런데 원고는 `p1_e06.txt:139` JAN «Guten Abend, Elisabeth, entschuldige …», 153행 ELISABETH «Flick, Jan. Da warst **du** noch nicht auf der Welt.»로 1-6에서 이미 du이고, 1-6 @note도 «Jan과 Elisabeth도 du»다. 노트를 «1-6부터»로 고친다.
- H2를 고치면 Georg 헬싱키 항목도 노트에서 함께 바꾼다.

---

## 확인했고 문제없는 항목 (재점검 불필요)
- **요일과 날짜:** @info와 대사의 «N월 N일 X요일», 독일어 «Wochentag, Datum» 쌍을 전부 계산했다. 모두 맞다(킬 만찬 2026-11-13 금, 2-5 «Freitag, 23. August»[2019], 2028-02-17 목, 2028-02-29 화, 2028-03-01 수 등).
- **@preview 47건:** «N부 N화 — «제목»(한국어 제목)»이 다음 화 @title·@title_ko와 모두 일치한다. 내용 요약도 다음 화의 장면 구성과 맞는다(예외 L4).
- **du/Sie 전환 지점은 모두 기획서대로:** Mira 2-4의 286행(du 시작), 3-10의 247행(Sie 복귀). Anna 4-3의 238~242행. Nowak 4-5의 293행. Claire 3-5의 226행(Sie), 4-11의 238행(du). 전환 전후로 이탈하는 대사는 없다. 스크립트가 잡은 의심 줄은 모두 제3자에게 한 말이거나 3인칭 sie였다.
- **숫자:** 14쪽 = 진짜 13쪽 + 가짜 4쪽(1장), 16 − 13 = 3쪽(진짜 4쪽 + 부속서 C 2쪽, 4-9의 166~168행). 02:17 절단, 01:48/01:52/02:11/02:14/02:31, 19:42(:10초)·19:43, 21:07. 금액 24만 → 4만(Forum Ostsee) + 20만 → 16만(로스토크) + 4만(Donau Risk 잔액 = 판코우 도청, 4-12의 55·199행). 3.6만은 별도 경로(4-7의 87행에서 명시). 38만(Greve 제안, 1-7·1-9·4-7). 135만(Laboe). «11»은 3/31 발명, 4/1 다리, 4/2 14:10, 4-11의 168행 «Ende März».
- **나이와 생년:** Sedov(1975년에 4세, 1989년에 18세 → 1971년생, 56), Anna(1988년 1월에 5세, 1989년 8월에 7세, 1982년생, 45), Lehnert(1977년에 8세, 58), Šimkus(1991년에 10세, 47), Winter(1985년에 15세, 57), Georg 1948년생 = Lenz(1948년 봄생, 2020년 봄 사망)와 토마스 학교 동기, Jan의 할머니(92세, 1944년에 9세).
- **@history에 반복된 사건**(슈피겔 1-1/2-11, 기욤 1-2/2-7/3-10, 플릭 1-6/4-7, 글리니커 2-5/2-6/4-12, 재보장 2-9/4-8, 1939 의정서 1-4/3-8, 헬싱키 3-8/4-10, 오토 욘 3-10/4-4, 바우첸 II 2-2/4-3, 핀란드 국경 4-5/4-10): 날짜와 수치가 서로 모순되지 않는다.
- **독일어 고유명사 철자**(Šimkus, Zieliński, Wróbel, Voß, Gudaitė, Schönfeld, Brückner, Kühn 등): 일관된다. `build.py check`도 48화 모두 통과했다.
