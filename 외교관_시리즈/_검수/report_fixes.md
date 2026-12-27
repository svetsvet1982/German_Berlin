# 최종 수정 기록 (report_fixes)

모든 수정은 턴 수, 화자 표기, 형식을 바꾸지 않았다. 수정 뒤 `build.py check`를 돌렸고 48화 모두 통과했다(각 150턴).

## 1. 팔크가 Georg에게 Sie를 쓴 줄 → du (p4_e12)
- `p4_e12.txt` FALK: «Sie haben Ihren Teil bezahlt, Vater. … an dem ich Ihnen Sedovs Antwort gebracht habe.» → «Du hast deinen Teil bezahlt, Vater. … an dem ich dir Sedovs Antwort gebracht habe.» 한국어는 원래 존댓말이라 그대로 두었다.
- 시리즈 전체 점검: Georg가 나오는 장면의 FALK 대사를 모두 확인했다. 팔크가 Georg에게 Sie를 쓴 곳은 이 한 줄뿐이었다. 나머지는 제3자에게 한 말이었다.

## 2. Georg의 헬싱키 근무를 1974–79년으로 통일
- `p1_e12.txt` GEORG: «Ja. Ich habe in dem Jahr vieles unterschrieben. Zuerst den Vertrag für Helsinki, dann das hier.» → «Ja. Ich war gerade aus Helsinki zurück, und in dem Jahr habe ich vieles unterschrieben. Zuerst den Antrag auf einen neuen Dienstpass, dann das hier.» (그 뒤 «Ohne das zweite … So war das mit dem Reisen»은 그대로 둠)
  - 한국어: «그래. 그해엔 많은 걸 서명했지. 먼저 헬싱키 부임 계약서, 그다음에 그거.» → «그래. 헬싱키에서 막 돌아온 해였는데, 그해엔 많은 걸 서명했지. 먼저 새 관용 여권 신청서, 그다음에 그거.»
- `p3_e08.txt` FALK: «Du warst 1975 im Ministerium.» → «Du warst 1975 in Helsinki, an der Botschaft.» / 한국어 «1975년에 외무부에 계셨잖아요» → «1975년에 헬싱키 대사관에 계셨잖아요»
- `p3_e08.txt` GEORG: «… Rotkäppchen, im Flur der Abteilung.» → «… im Flur der Botschaft.» / 한국어 «과 복도에서» → «대사관 복도에서»
- 바꾸지 않은 곳: `p3_e12` «für einen Posten in Helsinki»(거짓말해서 얻은 자리라는 말이라 1974년 부임과 모순되지 않음), `p3_e08` «wenn ich aus dem Ministerium kam»(시기를 특정하지 않음).
- 노트: 아래 11번 참조. 기획서에는 헬싱키 시기가 적혀 있지 않아 고치지 않았다.

## 3. 팔크→Georg 한국어 반말 → 존댓말 (p1_e04, p1_e05)
- `p1_e04.txt`: «…아빠? 나야. 아니, 별일 없어. 그런데 혹시 빅토르 세도프라는 이름 들어 본 적 있어?» → «…아버지? 저예요. 아니요, 별일 없어요. 그런데 혹시 빅토르 세도프라는 이름 들어 보셨어요?»
- `p1_e04.txt`: «그냥 손님 명단에 있는 이름이야. 신경 쓰지 마.» → «그냥 손님 명단에 있는 이름이에요. 신경 쓰지 마세요.»
- `p1_e05.txt`: «…아빠? 나야.» → «…아버지? 저예요.» (같은 턴 앞부분은 Jan에게 하는 말이라 반말을 유지했다)
- `p1_e05.txt`: «어제 열 시 반에 엘리자베트한테 전화했지. 젊은 세도프가 아빠 안부를 묻더냐고. 낮엔 그 이름 모른다고 했잖아.» → «…전화하셨죠. 젊은 세도프가 아버지 안부를 묻더냐고요. 낮엔 그 이름 모른다고 하셨잖아요.»
- `p1_e05.txt`: «그럼 내가 대사관에 간 건 어떻게 알았어? 엘리자베트도 몰랐는데.» → «그럼 제가 대사관에 간 건 어떻게 아셨어요? 엘리자베트도 몰랐는데요.»
- `p1_e05.txt`: «무슨 옛날 일, 아빠?» → «무슨 옛날 일이요, 아버지?»
- 독일어 «Papa»는 그대로 두었다. Georg 장면의 팔크 한국어 대사를 전부 다시 훑었다. 반말로 보인 줄은 모두 Elisabeth나 Jan에게 한 말이었다.

## 4. 윈터 → 빈터, 질린스키 → 지엘린스키
- `p1_e02.txt` «윈터 박사님» → «빈터 박사님»
- `p1_e06.txt` «윈터 박사가 결재했어요» → «빈터 박사가»
- `연속성_노트_1-2부_전체.md` «윈터 박사에 대해» → «빈터 박사에 대해»
- `p1_e03.txt` «제 비서실장 질린스키 씨입니다» → «지엘린스키 씨». p4_e05에서는 «파베우 씨»로만 부르므로 고칠 곳이 없었다.

## 5. Claire «5월 29일 이후» → «파리 이후» (p4_e11)
- «So hast du mich seit dem neunundzwanzigsten Mai nicht mehr genannt.» → «… seit Paris nicht mehr genannt.» / «5월 29일 이후로» → «파리 이후로»

## 6. 경고 지연 14일 → 13일 (p3_e03)
- SIMKUS «Ihr Versprechen vierzehn Tage lang in einer Schublade» → «dreizehn Tage lang» / «2주 동안 서랍에» → «13일 동안 서랍에»
- SIMKUS «Ihre Warnung vierzehn Tage hat liegen lassen» → «dreizehn Tage» / «2주 동안 묵혀 둔» → «13일 동안 묵혀 둔»
- 바꾸지 않은 곳: 같은 화의 LEHNERT «… vierzehn Tage gebraucht hat»(2주). Lehnert는 5/10 전화부터 세므로 14일이 맞다.

## 7. @info «다섯째 주» 등 → 실제 날짜 (2027-03-01 = 월요일로 계산해 요일 확인)
- `p2_e06.txt` «2027년 3월 다섯째 주 수요일 새벽부터 금요일 밤까지» → «2027년 3월 31일 수요일 새벽부터 4월 2일 금요일 밤까지»
- `p2_e07.txt` «2027년 3월 다섯째 주 토요일 새벽부터 일요일 아침까지» → «2027년 4월 3일 토요일 새벽부터 4월 4일 일요일 아침까지»
- `p2_e08.txt` «2027년 4월 초, 여섯째 주 월요일 하루» → «2027년 4월 5일 월요일 하루»
- `p2_e09.txt` «2027년 4월 초, 여섯째 주 화요일 하루» → «2027년 4월 6일 화요일 하루» (p2_e10 @info «4월 6일 화요일 밤»과 이어짐)

## 8. 낮은 우선순위 항목
- `p1_e09.txt` @preview: «케이블을 끊은 그림자 선단 유조선 «Marisol»» → «케이블 위를 지나간 그림자 선단 유조선 «Marisol»» (케이블을 끊은 배는 Akademik Sorin이고 Marisol은 미끼)
- `p1_e01.txt` @note: «독일은 폴란드·리투아니아·프랑스와 함께» → «폴란드·발트 3국·프랑스와 함께»
- `p4_e12.txt` @note 추가: «※ 등장인물 소개의 나이는 2027년 7월 기준입니다. 이번 화는 2028년 3월까지 이어지므로, 마지막 장면에서는 몇몇 인물이 한 살 더 많습니다.» (@cast 나이는 그대로 둠)
- `p4_e12.txt` @cast ALDENHOVEN: «… 협박 전화의 목소리 (66)» → «… 협박 전화의 목소리(2부·4부 2화의 STIMME) (66)» (L10)
- `p4_e12.txt` 반복된 Jan 대사(7월 장면): «Deine stehen seit dem elften Juni bei null. Die von anderen Leuten fangen gerade erst an.» → «Deine Spalte ist geschlossen. Die von anderen Leuten fangen gerade erst an.» / 한국어 «콘스탄틴 건 6월 11일부터 0이에요.» → «콘스탄틴 칸은 닫혔어요.» 결정타인 2028년 3월 장면의 «Du stehst seit dem elften Juni bei null …»은 남겼다.
- 한국어 표기 통일(원고 전체, 다수형 기준):
  - 샤우세 거리 → **쇼세 거리** (p2_e10 5곳, p3_e07 1곳). 6 대 6 동수였다. Chaussee의 발음과 외래어 표기에 맞는 쪽을 골랐다.
  - 빌헬름슈트라세 → **빌헬름 거리** (p4_e06 4곳, p4_e08 1곳). 역사 용어 «빌헬름슈트라세 재판»(p4_e01 @history와 대사)은 그대로 두었다.
  - 모렌슈트라세 → **모렌 거리** (p2_e01 2곳)
  - 시프바우어담 → **쉬프바우어담** (p2_e08 @info)
  - 로트캐프헨 → **로트켑헨** (p4_e11, p4_e12)
  - 표트르 노바크 → **피오트르 노바크** (p3_e05)
  - 게리 파워스 → **개리 파워스** (p4_e12 @history)
  - 쇤베르크 클라이스트 공원 → **쇠네베르크 클라이스트 공원** (p4_e12 @info. 같은 화 @history의 «쇠네베르크»와 맞춤)

## 9. Bystrow 판결 법원 → OLG Brandenburg (p2_e05)
- SEDOV «Ein Patriot, den das Kammergericht zu lebenslanger Haft verurteilt hat.» → «… den das Oberlandesgericht Brandenburg …» / «베를린 고등법원이» → «브란덴부르크 고등법원이»
- MIRA «September 2025, Kammergericht, wieder lebenslang …» → «September 2025, Oberlandesgericht Brandenburg, …» / «2025년 9월, 고등법원.» → «2025년 9월, 브란덴부르크 고등법원.»
- FALK «… verurteilt vom Kammergericht.» → «… verurteilt vom Oberlandesgericht.» (한국어 «고등법원에서»는 그대로 둠)
- @note 표현 초점: «Kammergericht(베를린 고등법원)» → «Oberlandesgericht(고등법원, 베를린의 고등법원은 Kammergericht)». 같은 화의 크라시코프 판결에는 Kammergericht가 계속 나오므로 이 단어 설명을 남겼다.
- `연속성_노트_1-2부_전체.md` Bystrow 항목: «2025년 9월 베를린 고등법원» → «2025년 9월 브란덴부르크 고등법원(OLG Brandenburg) … (범행지가 브란덴부르크주이므로 Kammergericht 아님)»
- 바꾸지 않은 곳: 크라시코프 판결(p2_e05 MIRA «Im Dezember 2021 hat das Kammergericht …», p2_e10 ALBERS «Kammergericht 2021»)은 실제 역사라 그대로 두었다. Winter 기소(p4_e12 «Staatsschutzsenat des Kammergerichts», @info «베를린 고등법원 앞»)도 그대로다.

## 10. 작고 국소적인 개선
- `p3_e11.txt` «dass Jan festgenommen war» → «dass Jan offiziell festgenommen war» / «얀이 체포된 걸» → «얀이 공식적으로 체포된 걸»
- `p4_e01.txt`: 3부의 «수령 확인»에 맞췄다. 이 화 안에서 통일하려고 @note만이 아니라 대사의 한국어도 모두 바꿨다.
  - @note «den Eingang bestätigen(접수를 확인하다)» → «(수령을 확인하다)»
  - «접수는 서면으로 확인됐고» → «수령은 …», «접수 확인서»(2곳) → «수령 확인서», «접수 확인, 검토하겠다» → «수령 확인, …», «문서의 접수를 공개적으로 확인했어요» → «문서의 수령을 …», ««접수 확인»이라고 … 접수 확인은 두 줄» → «수령 확인»
- `p2_e11.txt` «vier Wochen lang auf Friedhöfen und Brücken» → «wochenlang …» / «4주 동안» → «몇 주 동안»
- `p4_e02.txt` LEHNERT «Ihre Versorgung bleibt, Ihr Name bleibt sauber» → «Sie bekommen Altersgeld, Ihr Name bleibt sauber» / «연금도 그대로고» → «노령 수당도 나오고» (4-12 @history의 Altersgeld 설명과 맞음)
- `p4_e06.txt` KOCH «durch die dünne Wand zum Arbeitszimmer» → «durch die offene Küchentür» / «서재 쪽 얇은 벽을 통해서 좀 약하게요» → «열린 부엌문으로 좀 약하게요»

## 11. 연속성 노트
- `연속성_노트.md`
  - 호칭: «Elisabeth↔Jan(1-10부터)» → «(1-6부터)»
  - Georg 인물 항목: «IM «Kranich»(1979. 5. 12), 헬싱키 근무» → «IM «Kranich»(1979. 5. 12, 헬싱키에서 귀국한 해), 헬싱키 대사관 수습 외교관(Attaché) 1974–79»
  - 유출 경로: 와이파이 분석 «사흘 일찍»을 덧붙였다. **Wróbel 봉투 = Anna 세트의 복사본** 항목을 새로 넣었다.
  - 4-3: «공증 1/19 정오» → «1/19 늦은 오전»
  - 4-2: «소송 전날 누가 돌렸나» → «소송 직전 누가 돌렸나»
  - 4-9: «(핀란드는 24시간 전 요구)» → «(핀란드는 전날 밤까지 서명 요구)»
  - 새 절 «최종 점검 확정 사항(48화 완결 후 정리)»를 «고정 설정» 끝에 넣었다. 내용: 호칭, Georg 경력, 1-10 부엌, 3-2 03:20/04:50, 3-7 6/3 낮, 13일/14일, 4-2, 4-3, 4-9, 4-11 «seit Paris», Bystrow 법원, 2-6~2-9 날짜, 한국어 표기 표준.
- `연속성_노트_1-2부_전체.md`
  - «와이파이 분석(예정보다 이틀 일찍 완료)» → «사흘 일찍»
  - 1-10 «Jan: 오늘 처음 실제 팔크 집 부엌 식탁에 앉음. Elisabeth와 du.» → «오늘 처음으로 ‹알리바이의› 팔크 집 부엌 식탁을 제대로 봄(부엌 방문 자체는 1-6이 처음). Elisabeth와 du(1-6부터).»
  - 서약서 항목 «헬싱키 부임 계약과 같은 해이고» → «헬싱키 근무(1974–79)에서 귀국한 해이고, 먼저 새 관용 여권 신청서, 그다음 서약서 —»
  - Bystrow 법원(9번 참조), «윈터» → «빈터»(4번 참조)
- `연속성_노트_3부_전체.md`
  - 3-2 요약 줄: «5/27(목) 04:50 비슈티티스 총격» → «03:20 비슈티티스 총격(04:50 Lehnert 전화)»
  - 3-7: «문안은 6/3 오후 이미 Lehnert» → «6/3 낮(대관람차 시각) 이미 Lehnert»
  - 호칭 «Elisabeth↔Jan: du(1-10부터)» → «(1-6부터)»
  - 31번 «Georg는 헬싱키 부임과 같은 해(1979)에 서약» → «헬싱키 근무(1974–79)를 마치고 귀국한 해(1979)에 서약»
- `시리즈_기획서.md`: 헬싱키 시기나 법원을 적은 곳이 없어 고치지 않았다.

## 하지 않은 것(이유)
- Bystrow의 수감지 «테겔»(tagline, 2-5, 2-6 @note, 2-10, 노트): OLG Brandenburg 판결이면 보통 브란덴부르크 교도소에 수감되지만, 다른 곳으로 이감될 수도 있다. 여러 화에 걸쳐 바뀌어야 해서 그대로 두었다.
- 4-12 @cast 나이 숫자: 숫자는 바꾸지 않고 기준 시점만 @note로 밝혔다.
- 각 화 보고서에 남은 그 밖의 «경미» 항목(Lacombe «seit dem Herbst», 1-8 «seit sechzig Jahren», 1-11 «drei Wochen», 1-12 «einen Tag zu früh», 4-8 비스마르크 1896, 같은 화자가 연달아 말하는 턴, Nowak의 정오 약속): 지시 범위 밖이거나 바꾸면 다른 곳까지 손대야 해서 두었다.
