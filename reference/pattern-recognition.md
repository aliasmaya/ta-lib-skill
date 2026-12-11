# Pattern Recognition — 61 functions

Candlestick pattern detectors. Output is an `int` level: 0 = no pattern, otherwise ±100 (pattern), ±80 (weaker form), ±200 (confirmation of the same pattern on a later bar).

Source: <https://ta-lib.org/functions/#pattern-recognition> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [CDL2CROWS](#cdl2crows) | Three-candle bearish reversal pattern: a long white candle, then a black candle gapping up, then a black… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3BLACKCROWS](#cdl3blackcrows) | A four-bar pattern: a white candle followed by three consecutive black (down) candles with successively… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3INSIDE](#cdl3inside) | A three-candle reversal pattern: a long real body, then a short real body totally engulfed by it (a hara… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3LINESTRIKE](#cdl3linestrike) | A four-candle pattern: three same-color candles with consecutively higher (or lower) closes, each openin… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3OUTSIDE](#cdl3outside) | A three-candle pattern: an engulfing pair (candle 2's body fully engulfs candle 1's body) followed by a… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3STARSINSOUTH](#cdl3starsinsouth) | A three-candle bullish reversal pattern of three consecutive black candles that progressively shrink and… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDL3WHITESOLDIERS](#cdl3whitesoldiers) | A three-candle pattern of consecutive white candles with progressively higher closes, each opening withi… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLABANDONEDBABY](#cdlabandonedbaby) | A three-candle reversal pattern: a long body, then a gapped-away doji, then a body of opposite color tha… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLADVANCEBLOCK](#cdladvanceblock) | Three-candle bearish reversal pattern: three white candles with consecutively higher closes whose advanc… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLBELTHOLD](#cdlbelthold) | Single-candle pattern with a long real body that opens at (or near) its extreme. A bullish belt-hold is… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLBREAKAWAY](#cdlbreakaway) | A five-candle reversal pattern: a long first candle, a same-colored second candle that gaps away from it… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLCLOSINGMARUBOZU](#cdlclosingmarubozu) | Single-candle pattern: a long real body whose closing end has no or very short shadow, so the close sits… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLCONCEALBABYSWALL](#cdlconcealbabyswall) | A four-candle pattern: two black marubozus, then a black candle that gaps down but pokes its upper shado… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLCOUNTERATTACK](#cdlcounterattack) | A two-candle pattern of two long, opposite-colored real bodies whose closing prices are (nearly) equal.… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLDARKCLOUDCOVER](#cdldarkcloudcover) | A two-candle bearish reversal pattern: a long white candle followed by a black candle that opens above t… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLDOJI](#cdldoji) | Single-candle Doji recognizer: fires when the real body (\|close-open\|) is at or below the BodyDoji thr… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLDOJISTAR](#cdldojistar) | A two-candle reversal pattern: a long real body followed by a doji whose real body gaps away from it (up… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLDRAGONFLYDOJI](#cdldragonflydoji) | Single-candle pattern: a doji (open and close nearly equal) sitting at the top of the range, with no mea… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLENGULFING](#cdlengulfing) | A two-candle reversal pattern where the second candle's real body engulfs the first candle's opposite-co… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLEVENINGDOJISTAR](#cdleveningdojistar) | A three-candle bearish reversal pattern: a long white candle, a doji that gaps up (the star), then a bla… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLEVENINGSTAR](#cdleveningstar) | A three-candle bearish reversal pattern: a long white candle, a short-bodied star gapping up, then a bla… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLGAPSIDESIDEWHITE](#cdlgapsidesidewhite) | A three-candle pattern: a first candle followed by two white candles of similar body size that both gap… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLGRAVESTONEDOJI](#cdlgravestonedoji) | Single-candle doji whose open and close sit at the low of the day, leaving a long upper shadow and no lo… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHAMMER](#cdlhammer) | Single-candle pattern: a small real body at the top of the range with a long lower shadow and little or… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHANGINGMAN](#cdlhangingman) | Single candle with a small real body, a long lower shadow, and little/no upper shadow, sitting at or nea… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHARAMI](#cdlharami) | Two-candle pattern: a long real body followed by a short real body contained within the first candle's r… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHARAMICROSS](#cdlharamicross) | A two-candle reversal pattern: a long real body followed by a doji whose real body is contained within t… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHIGHWAVE](#cdlhighwave) | Single-candle pattern: a short real body with both a very long upper and a very long lower shadow. Signa… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHIKKAKE](#cdlhikkake) | A 3-bar pattern: an inside bar followed by a false breakout, optionally later confirmed by a follow-thro… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHIKKAKEMOD](#cdlhikkakemod) | A four-candle pattern: two successively narrower inside bars, then a breakout bar, with the second candl… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLHOMINGPIGEON](#cdlhomingpigeon) | Two-candle pattern: a long black candle followed by a small black candle whose real body sits inside the… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLIDENTICAL3CROWS](#cdlidentical3crows) | A three-candle bearish reversal pattern: three consecutive declining black candles, each with a very sho… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLINNECK](#cdlinneck) | A two-candle in-neck pattern: a long black candle followed by a white candle that opens below the prior… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLINVERTEDHAMMER](#cdlinvertedhammer) | Single-candle pattern: a small real body with a long upper shadow and little-to-no lower shadow that gap… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLKICKING](#cdlkicking) | Two-candle pattern of two opposite-color marubozu (long bodies with very short shadows) separated by a p… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLKICKINGBYLENGTH](#cdlkickingbylength) | A two-candle pattern of two opposite-color marubozu (long body, very short shadows on both ends) separat… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLLADDERBOTTOM](#cdlladderbottom) | Five-candle bullish reversal pattern: three consecutively lower black candles, a fourth black candle wit… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLLONGLEGGEDDOJI](#cdllongleggeddoji) | Single-candle doji (open ~ close) with at least one long shadow. Signals market indecision, not a direct… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLLONGLINE](#cdllongline) | A single-candle pattern: a long real body with short upper and short lower shadow. The signal direction… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLMARUBOZU](#cdlmarubozu) | Single candle with a long real body and no/very-short upper and lower shadows, so open and close sit at… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLMATCHINGLOW](#cdlmatchinglow) | A two-candle pattern of two consecutive black (bearish) candles with equal closes (within a tolerance).… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLMATHOLD](#cdlmathold) | A five-candle bullish continuation pattern: a long white candle, an upside real-body-gapped small black… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLMORNINGDOJISTAR](#cdlmorningdojistar) | A three-candle bullish reversal pattern: a long black candle, then a doji that gaps down, then a white c… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLMORNINGSTAR](#cdlmorningstar) | A three-candle bottom-reversal pattern: a long black candle, a small-bodied star gapping down, then a wh… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLONNECK](#cdlonneck) | A two-candle on-neck pattern: a long black candle followed by a white candle that opens below the prior… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLPIERCING](#cdlpiercing) | Two-candle pattern: a long black candle followed by a long white candle that opens below the prior low a… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLRICKSHAWMAN](#cdlrickshawman) | Single-candle doji with two long shadows whose body sits near the midpoint of the high-low range. It is… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLRISEFALL3METHODS](#cdlrisefall3methods) | A five-candle continuation pattern: a long candle, three small counter-color candles that stay partly wi… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSEPARATINGLINES](#cdlseparatinglines) | A two-candle continuation pattern: the second candle opposes the first in color, opens at the same price… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSHOOTINGSTAR](#cdlshootingstar) | Single-candle pattern: a small real body with a long upper shadow and little-to-no lower shadow that gap… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSHORTLINE](#cdlshortline) | Single-candle pattern: a short real body with short upper and lower shadows (a small-range candle). Not… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSPINNINGTOP](#cdlspinningtop) | Single-candle pattern: a small real body with both an upper and a lower shadow longer than the body. Sig… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSTALLEDPATTERN](#cdlstalledpattern) | A three-candle pattern of three white candles with consecutively higher closes where the third loses mom… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLSTICKSANDWICH](#cdlsticksandwich) | A three-candle bullish reversal pattern: two black candles (1st and 3rd) sandwiching a white candle, whe… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLTAKURI](#cdltakuri) | Single-candle pattern: a doji whose open and close sit at the high (no/very short upper shadow) with a v… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLTASUKIGAP](#cdltasukigap) | A three-candle pattern: a real-body-gapping candle followed by an opposite-color candle that opens insid… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLTHRUSTING](#cdlthrusting) | A two-candle pattern: a long black candle followed by a white candle that opens below the prior low and… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLTRISTAR](#cdltristar) | A three-candle pattern of three consecutive doji where the middle doji is a star (its body gaps away fro… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLUNIQUE3RIVER](#cdlunique3river) | A three-candle bullish reversal pattern: a long black candle, then a black harami candle that makes a lo… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLUPSIDEGAP2CROWS](#cdlupsidegap2crows) | A three-candle bearish reversal pattern: a long white candle, then a small black candle gapping up (a ga… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CDLXSIDEGAP3METHODS](#cdlxsidegap3methods) | A three-candle continuation pattern: two same-color candles separated by a real-body gap, followed by an… | open, high, low, close | 1 | start-indep. | 0.4.0 |

\* not yet in ta-lib-python 0.8.4.

## Details

### CDL2CROWS — Two Crows

`talib.CDL2CROWS(open, high, low, close)` → ndarray

Three-candle bearish reversal pattern: a long white candle, then a black candle gapping up, then a black candle that opens inside the second body and closes down inside the first white body. A hit (-100) signals a bearish reversal; significant in an uptrend, which this function does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Two Crows pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the prior uptrend the pattern classically assumes for significance.
- Bulkowski's testing found this reverses bearishly only 54% of the time — "near random" — despite the pattern's classic always-bearish label; the breakout direction cannot be predicted with any real accuracy. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 64th of 103 patterns by how often it occurs (Two Crows), and it fires once in about 16,000 daily crypto bars.

**See also.** `CDLUPSIDEGAP2CROWS`, `CDLIDENTICAL3CROWS`

### CDL3BLACKCROWS — Three Black Crows

`talib.CDL3BLACKCROWS(open, high, low, close)` → ndarray

A four-bar pattern: a white candle followed by three consecutive black (down) candles with successively lower closes, each opening inside the prior black's real body. It is a bearish reversal signal. A hit (-100) signals a bearish reversal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Three Black Crows pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the prior mature uptrend the pattern classically assumes for significance.
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 60th of 103 patterns by how often it occurs (Three Black Crows), and it fires 13 times in about 16,000 daily crypto bars.

**See also.** `CDL3WHITESOLDIERS`, `CDLIDENTICAL3CROWS`, `CDLADVANCEBLOCK`

### CDL3INSIDE — Three Inside Up/Down

`talib.CDL3INSIDE(open, high, low, close)` → ndarray

A three-candle reversal pattern: a long real body, then a short real body totally engulfed by it (a harami), then a third candle of opposite color to the first that closes past the first candle's open. Signals a bullish reversal (three inside up, significant in a downtrend) or a bearish reversal (three inside down, significant in an uptrend).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Three Inside Down — bearish reversal, most meaningful after an uptrend |
| 0 | No pattern |
| 100 | Three Inside Up — bullish reversal, most meaningful after a downtrend |

**Watch out.**
- Does not verify the prior trend the pattern classically assumes (three inside up is meaningful in a downtrend, three inside down in an uptrend).
- Bulkowski's testing found Three Inside Up succeeds as a bullish reversal 65% of the time (rank 20 of 103 overall) and Three Inside Down succeeds as a bearish reversal 60% of the time (rank 56 of 103) — both meaningfully better than a coin flip. (thepatternsite.com)

**See also.** `CDLHARAMI`, `CDL3OUTSIDE`, `CDLENGULFING`

### CDL3LINESTRIKE — Three-Line Strike

`talib.CDL3LINESTRIKE(open, high, low, close)` → ndarray

A four-candle pattern: three same-color candles with consecutively higher (or lower) closes, each opening within or near the prior real body, then a fourth opposite-color candle that opens beyond the third close and closes past the first candle's open. TA-Lib emits a signed continuation-style signal keyed to the color of the first three candles, traditionally read as significant only inside a trend matching those three candles.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Three-Line Strike — three falling candles abruptly erased by one strong reversal bar; classically read as a bearish continuation despite the apparent reversal |
| 0 | No pattern |
| 100 | Bullish Three-Line Strike — three rising candles abruptly erased by one strong reversal bar; classically read as a bullish continuation despite the apparent reversal |

**Watch out.**
- Does not verify the surrounding trend the pattern classically assumes for significance.
- TA-Lib's sign follows the classic continuation reading. Thomas Bulkowski's statistical study of the pattern (*Encyclopedia of Candlestick Charts*) found the opposite in practice — it acted as a reversal far more often than a continuation — so traders who follow his research read this pattern's signal in the opposite direction from what its sign here suggests.
- Rare in Bulkowski's tests: he ranks the bullish form 95th and the bearish 94th of 103 patterns by how often they occur (bullish, bearish). It fires more often in crypto: 67 times in about 16,000 daily bars.

**See also.** `CDL3WHITESOLDIERS`, `CDL3BLACKCROWS`

### CDL3OUTSIDE — Three Outside Up/Down

`talib.CDL3OUTSIDE(open, high, low, close)` → ndarray

A three-candle pattern: an engulfing pair (candle 2's body fully engulfs candle 1's body) followed by a third candle that confirms in the engulfing direction. Signals a bullish reversal (Three Outside Up) or bearish reversal (Three Outside Down).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Three Outside Down — bearish reversal, most meaningful after an uptrend |
| 0 | No pattern |
| 100 | Three Outside Up — bullish reversal, most meaningful after a downtrend |

**Watch out.**
- Does not verify the prior trend the pattern classically assumes (three outside up is meaningful in a downtrend, three outside down in an uptrend).
- Bulkowski's testing puts Three Outside Up at a 75% bullish-reversal success rate versus 69% for Three Outside Down — both notably higher than the closely related Three Inside Up/Down (65%/60%), i.e. the engulfing "outside" variant tests as more reliable than the harami "inside" variant. (thepatternsite.com)

**See also.** `CDL3INSIDE`, `CDLENGULFING`, `CDL3LINESTRIKE`

### CDL3STARSINSOUTH — Three Stars In The South

`talib.CDL3STARSINSOUTH(open, high, low, close)` → ndarray

A three-candle bullish reversal pattern of three consecutive black candles that progressively shrink and stabilize: a long black candle with a long lower shadow, a smaller black candle probing lower, then a small black marubozu contained within the second candle's range. A hit signals a bullish reversal; it is meaningful in a downtrend, which the function does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Three Stars In The South detected — a bullish bottom-reversal signal, most meaningful after a downtrend (unverified by the function) |

**Watch out.**
- Does not verify the prior downtrend the pattern classically assumes for significance.
- Thomas Bulkowski's statistical study found this has the best reversal rate of the 103 candlestick patterns he tracked (86% bullish reversal) — but that rests on just 9 occurrences in 4.7 million candle lines, and its overall post-breakout performance ranks dead last, 103rd of 103. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 99th of 103 patterns by how often it occurs (Three Stars in the South).

**See also.** `CDL3BLACKCROWS`, `CDLIDENTICAL3CROWS`, `CDL3WHITESOLDIERS`

### CDL3WHITESOLDIERS — Three Advancing White Soldiers

`talib.CDL3WHITESOLDIERS(open, high, low, close)` → ndarray

A three-candle pattern of consecutive white candles with progressively higher closes, each opening within/near the prior body and each with a very short upper shadow. A hit is a bullish reversal signal, most meaningful in a downtrend, which the code does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Three White Soldiers detected — a bullish reversal signal, most meaningful after a downtrend (unverified by the function) |

**Watch out.**
- Does not verify the prior downtrend the pattern classically assumes for significance.
- Bulkowski's testing found this reverses a downtrend 82% of the time, but cautions the high rate mostly reflects how rare downward breakouts are afterward — moves following an upward breakout perform poorly. (thepatternsite.com)

**See also.** `CDL3BLACKCROWS`, `CDLADVANCEBLOCK`, `CDLIDENTICAL3CROWS`

### CDLABANDONEDBABY — Abandoned Baby

`talib.CDLABANDONEDBABY(open, high, low, close, penetration=0.3)` → ndarray

A three-candle reversal pattern: a long body, then a gapped-away doji, then a body of opposite color that gaps back the other way and closes deep into the first body. Bullish (bottom) or bearish (top) reversal signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.3, ≥ 0 — Fraction of the 1st candle's real body the 3rd close must penetrate |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Abandoned Baby Top — an isolated doji stranded by gaps on both sides at a high, a rare but strong bearish reversal |
| 0 | No pattern |
| 100 | Abandoned Baby Bottom — an isolated doji stranded by gaps on both sides at a low, a rare but strong bullish reversal |

**Watch out.**
- Does not verify the prior trend the pattern classically assumes for significance.
- Bulkowski found the Abandoned Baby unusually reliable when it does occur: 70% success as a reversal, overall performance rank 9 of 103. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks the bullish form 92nd and the bearish 96th of 103 patterns by how often they occur (bullish, bearish).

**See also.** `CDLEVENINGDOJISTAR`, `CDLMORNINGDOJISTAR`, `CDLEVENINGSTAR`, `CDLMORNINGSTAR`

### CDLADVANCEBLOCK — Advance Block

`talib.CDLADVANCEBLOCK(open, high, low, close)` → ndarray

Three-candle bearish reversal pattern: three white candles with consecutively higher closes whose advance weakens (progressively smaller bodies and/or lengthening upper shadows). Signals that an uptrend's advance is being blocked. A hit (-100) is bearish: the advance is stalling/blocked; meaningful mainly within an existing uptrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Advance Block pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the prior uptrend the pattern classically assumes for significance.
- Although classically read as a bearish reversal, Bulkowski's testing found the Advance Block actually acts as a bullish continuation 64% of the time. (thepatternsite.com)

**See also.** `CDL3WHITESOLDIERS`, `CDLSTALLEDPATTERN`

### CDLBELTHOLD — Belt-hold

`talib.CDLBELTHOLD(open, high, low, close)` → ndarray

Single-candle pattern with a long real body that opens at (or near) its extreme. A bullish belt-hold is a long white candle with no/very short lower shadow; a bearish belt-hold is a long black candle with no/very short upper shadow. A white hit is bullish (opens at the low, closes strong); a black hit is bearish (opens at the high, closes weak).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle. Requires real body > BodyLong average (long body), then either: white body (close>=open) AND lower shadow < ShadowVeryShort average -> bullish; OR black body (close<open) AND upper shadow < ShadowVeryShort average -> bearish. No prior-trend or gap conditions are checked.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish belt-hold — opens at (or near) the high and sells off hard into the close, showing strong seller conviction |
| 0 | No pattern |
| 100 | Bullish belt-hold — opens at (or near) the low and rallies hard into the close, showing strong buyer conviction |

**Watch out.**
- Does not verify the prior trend that the pattern's bullish/bearish reading classically assumes.
- Bulkowski's testing ranks the bullish Belt-Hold's 71% reversal rate 11th of 103 patterns for pure reversal reliability (bearish reverses 68% of the time) — though its overall post-breakout performance rank is a more middling 62nd/63rd of 103. (thepatternsite.com)

**See also.** `CDLCLOSINGMARUBOZU`, `CDLMARUBOZU`, `CDLLONGLINE`

### CDLBREAKAWAY — Breakaway

`talib.CDLBREAKAWAY(open, high, low, close)` → ndarray

A five-candle reversal pattern: a long first candle, a same-colored second candle that gaps away from it by its real body, two more candles extending the move, and an opposite-colored fifth candle that closes back inside the gap. Emits a bullish signal (bottom reversal) or bearish signal (top reversal).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Breakaway — a gap-up advance gets erased by a sharp reversal candle, signaling a top |
| 0 | No pattern |
| 100 | Bullish Breakaway — a gap-down decline gets erased by a sharp reversal candle, signaling a bottom |

**Watch out.**
- Does not verify the prior trend the pattern classically assumes (a breakaway matters most against a preceding move).
- Bulkowski's data shows a directional asymmetry TA-Lib's symmetric output doesn't capture: bullish Breakaway reverses only 59% of the time ("near random"), while bearish Breakaway reverses 63% of the time overall. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks the bullish form 97th and the bearish 98th of 103 patterns by how often they occur (bullish, bearish).

**See also.** `CDLGAPSIDESIDEWHITE`, `CDLRISEFALL3METHODS`, `CDL3LINESTRIKE`

### CDLCLOSINGMARUBOZU — Closing Marubozu

`talib.CDLCLOSINGMARUBOZU(open, high, low, close)` → ndarray

Single-candle pattern: a long real body whose closing end has no or very short shadow, so the close sits at the candle's extreme. A strong directional bar, not a defined reversal/continuation signal — white is bullish, black is bearish.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle. Requires: (1) long real body: real body > the BodyLong average; AND (2) very short shadow at the closing end: if white (close>=open) upper shadow < the ShadowVeryShort average [close at/near high]; if black (close<open) lower shadow < the ShadowVeryShort average [close at/near low].

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Closing Marubozu (bearish) — closes right at the session low, sellers in full control into the close |
| 0 | No pattern |
| 100 | Closing Marubozu (bullish) — closes right at the session high, buyers in full control into the close |

**Watch out.**
- Bulkowski's testing found Closing Marubozu continues in its expected direction only marginally more than chance — 52% for the black variant — which he calls "near random." (thepatternsite.com)

**See also.** `CDLMARUBOZU`, `CDLLONGLINE`, `CDLBELTHOLD`

### CDLCONCEALBABYSWALL — Concealing Baby Swallow

`talib.CDLCONCEALBABYSWALL(open, high, low, close)` → ndarray

A four-candle pattern: two black marubozus, then a black candle that gaps down but pokes its upper shadow into the prior body, then a larger black candle fully engulfing the third. A hit signals a bullish reversal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Concealing Baby Swallow detected — a bullish reversal signal, most meaningful after a downtrend (unverified by the function) |

**Watch out.**
- Does not verify the preceding downtrend the pattern classically assumes.
- Despite the bullish-reversal label, Bulkowski's testing found this pattern actually behaves as a bearish continuation 75% of the time — though the finding rests on just 4 occurrences out of 4.7 million candle lines, and it ranks 101st of 103 patterns overall. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it last of 103 patterns by how often it occurs (Concealing Baby Swallow).

**See also.** `CDLMARUBOZU`, `CDLENGULFING`

### CDLCOUNTERATTACK — Counterattack

`talib.CDLCOUNTERATTACK(open, high, low, close)` → ndarray

A two-candle pattern of two long, opposite-colored real bodies whose closing prices are (nearly) equal. Emits a bullish signal when the second candle is white and a bearish signal when it is black (a reversal signal, though its trend context is not checked).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Counterattack — a strong rally is matched and stopped cold by an equally strong opposite close, a reversal warning at a top |
| 0 | No pattern |
| 100 | Bullish Counterattack — a strong decline is matched and stopped cold by an equally strong opposite close, a reversal warning at a bottom |

**Watch out.**
- Does not verify the prior trend the reversal signal classically assumes.
- Bulkowski's testing found the bearish Counterattack/Meeting Lines does not reliably reverse at all — it acts as a bullish CONTINUATION 51% of the time — and the bullish version reverses only 56% of the time, both "near random" by his classification. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks the bullish form 72nd and the bearish 63rd of 103 patterns by how often they occur (bullish Meeting Lines, bearish Meeting Lines).

**See also.** `CDLPIERCING`, `CDLDARKCLOUDCOVER`, `CDLGAPSIDESIDEWHITE`

### CDLDARKCLOUDCOVER — Dark Cloud Cover

`talib.CDLDARKCLOUDCOVER(open, high, low, close, penetration=0.5)` → ndarray

A two-candle bearish reversal pattern: a long white candle followed by a black candle that opens above the prior high and closes deep into the prior white body past a penetration threshold. Signals a potential top. A hit (-100) is a bearish reversal signal, most meaningful after an uptrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.5, ≥ 0 — Fraction of candle 1's real body that candle 2's close must penetrate below close[i-1]; larger values require deeper penetration |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Dark Cloud Cover pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding uptrend the bearish reversal classically assumes.

**See also.** `CDLPIERCING`, `CDLENGULFING`, `CDLONNECK`

### CDLDOJI — Doji

`talib.CDLDOJI(open, high, low, close)` → ndarray

Single-candle Doji recognizer: fires when the real body (|close-open|) is at or below the BodyDoji threshold. Market indecision; neither bullish nor bearish on its own.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** match if |close-open| le CandleAverage(BodyDoji)

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No doji |
| 100 | Doji detected — market indecision; neither bullish nor bearish on its own |

**See also.** `CDLDOJISTAR`, `CDLDRAGONFLYDOJI`, `CDLGRAVESTONEDOJI`, `CDLLONGLEGGEDDOJI`

### CDLDOJISTAR — Doji Star

`talib.CDLDOJISTAR(open, high, low, close)` → ndarray

A two-candle reversal pattern: a long real body followed by a doji whose real body gaps away from it (up after a white body, down after a black body). Signals a potential reversal of the prevailing trend. A hit flags a likely trend reversal; true direction depends on the prevailing trend (bullish in a downtrend, bearish in an uptrend), which the code does not itself verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two candles. Candle 1: long real body (realbody > BodyLong average). Candle 2: doji (realbody <= BodyDoji average). Gap: either candle 1 white (color==1) AND candle 2 real body gaps up above it (the real bodies gap up), or candle 1 black (color==-1) AND candle 2 real body gaps down below it (the real bodies gap down).

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Doji Star gapping up after a strong advance — waning momentum, a bearish warning if it appears in an uptrend |
| 0 | No pattern |
| 100 | Doji Star gapping down after a strong decline — waning momentum, a bullish warning if it appears in a downtrend |

**Watch out.**
- Does not verify the prior trend the reversal signal classically assumes.
- Bulkowski's testing contradicts the classic reading for the bullish case: theory says a bullish Doji Star (gapping down after a black candle) should be a bullish reversal, but he found it instead acts as a bearish CONTINUATION 64% of the time — almost 2 out of 3, the opposite of the textbook signal. (thepatternsite.com)

**See also.** `CDLMORNINGDOJISTAR`, `CDLEVENINGDOJISTAR`, `CDLDOJI`, `CDLMORNINGSTAR`, `CDLEVENINGSTAR`

### CDLDRAGONFLYDOJI — Dragonfly Doji

`talib.CDLDRAGONFLYDOJI(open, high, low, close)` → ndarray

Single-candle pattern: a doji (open and close nearly equal) sitting at the top of the range, with no meaningful upper shadow and a long lower shadow. A reversal signal, but its bullish/bearish meaning depends on the prior trend (the code does not judge direction). A hit marks a dragonfly doji; treated as a potential reversal, but direction (bullish/bearish) must be read from the trend it appears in.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Single candle. realbody <= BodyDoji average (doji body) AND upper shadow < ShadowVeryShort average (no/very short upper shadow) AND lower shadow > ShadowVeryShort average (lower shadow present, not very short). No color, gap, or trend test.

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Dragonfly Doji detected — a potential reversal; direction (bullish/bearish) must be read from the prevailing trend, which this function does not check |

**Watch out.**
- Does not verify the prior trend that determines the pattern's bullish/bearish meaning.
- Bulkowski's testing found this reverses the prior trend only about 50% of the time — statistically no better than a coin flip — and ranks 98th of 103 candlestick patterns for post-breakout performance. (thepatternsite.com)

**See also.** `CDLDOJI`, `CDLGRAVESTONEDOJI`, `CDLLONGLEGGEDDOJI`, `CDLTAKURI`

### CDLENGULFING — Engulfing Pattern

`talib.CDLENGULFING(open, high, low, close)` → ndarray

A two-candle reversal pattern where the second candle's real body engulfs the first candle's opposite-colored real body. Bullish (white engulfs black) or bearish (black engulfs white) reversal signal; ideally after a downtrend (bullish) or uptrend (bearish), which the code does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish engulfing: the black body fully swallows the prior white body — a strong reversal signal |
| -80 | Bearish engulfing, weaker variant: one edge of the two bodies lines up exactly rather than fully overhanging it |
| 0 | No pattern |
| 80 | Bullish engulfing, weaker variant: one edge of the two bodies lines up exactly rather than fully overhanging it |
| 100 | Bullish engulfing: the white body fully swallows the prior black body — a strong reversal signal |

**Watch out.**
- Does not verify the prior trend (down for bullish, up for bearish) the reversal classically assumes.
- Bulkowski's testing found bearish Engulfing has a strong 79% reversal rate (5th-best of 103 patterns by that measure alone) but a weak overall post-breakout performance rank of 91st of 103 — the reversal fires reliably but rarely sustains. Bullish Engulfing reverses 63% of the time with a similarly weak overall rank of 84th of 103. (thepatternsite.com)

**See also.** `CDLHARAMI`, `CDLCOUNTERATTACK`, `CDLHARAMICROSS`

### CDLEVENINGDOJISTAR — Evening Doji Star

`talib.CDLEVENINGDOJISTAR(open, high, low, close, penetration=0.3)` → ndarray

A three-candle bearish reversal pattern: a long white candle, a doji that gaps up (the star), then a black candle closing well down into the first candle's body. A stricter Evening Star whose middle candle must be a doji. Hit (-100) signals a bearish top reversal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.3, ≥ 0 — Fraction of the 1st real body the 3rd candle's close must penetrate; larger demands a deeper close into the first body |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Evening Doji Star pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding uptrend the bearish reversal classically assumes.
- Rare in Bulkowski's tests: he ranks it 81st of 103 patterns by how often it occurs (Evening Doji Star). It fires more often in crypto: 25 times in about 16,000 daily bars.

**See also.** `CDLEVENINGSTAR`, `CDLMORNINGDOJISTAR`, `CDLDOJISTAR`, `CDLABANDONEDBABY`

### CDLEVENINGSTAR — Evening Star

`talib.CDLEVENINGSTAR(open, high, low, close, penetration=0.3)` → ndarray

A three-candle bearish reversal pattern: a long white candle, a short-bodied star gapping up, then a black candle closing well down into the first candle's body. A hit signals a bearish reversal (most significant in an uptrend).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.3, ≥ 0 — Fraction of the 1st candle's real body the 3rd close must penetrate below the 1st close; larger requires deeper penetration |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Evening Star pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding uptrend the bearish reversal classically assumes.
- The third candle only needs a body longer than short, not the full long body some definitions require.

**See also.** `CDLEVENINGDOJISTAR`, `CDLMORNINGSTAR`, `CDLMORNINGDOJISTAR`, `CDL3STARSINSOUTH`

### CDLGAPSIDESIDEWHITE — Up/Down-gap side-by-side white lines

`talib.CDLGAPSIDESIDEWHITE(open, high, low, close)` → ndarray

A three-candle pattern: a first candle followed by two white candles of similar body size that both gap the same direction (up or down) from the first candle's real body and open at about the same level. It is a continuation signal whose sign reports the gap direction; the code does not verify a prior trend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish continuation: two similar white candles gapped down together and held the gap, suggesting the decline will resume |
| 0 | No pattern |
| 100 | Bullish continuation: two similar white candles gapped up together and held the gap, suggesting the advance will resume |

**Watch out.**
- Does not verify the prior trend the continuation signal classically assumes.
- Bulkowski's data shows the bullish form continues as labeled 66% of the time; the bearish form's 56% continuation rate is "near random", and Bulkowski cautions the bearish sample is too thin to trust. (thepatternsite.com)
- Rare in Bulkowski's tests: he ranks the bullish form 73rd and the bearish 86th of 103 patterns by how often they occur (bullish, bearish). It fires more often in crypto: 18 times in about 16,000 daily bars.

**See also.** `CDLTASUKIGAP`, `CDLXSIDEGAP3METHODS`

### CDLGRAVESTONEDOJI — Gravestone Doji

`talib.CDLGRAVESTONEDOJI(open, high, low, close)` → ndarray

Single-candle doji whose open and close sit at the low of the day, leaving a long upper shadow and no lower shadow. A doji variant whose bullish/bearish meaning depends on the surrounding trend, which the code does not judge. A hit marks a gravestone doji; its bullish vs bearish reversal meaning must be read against the prevailing trend, which this function does not check.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle. Detected when all hold: (1) doji body: realbody |close-open| <= BodyDoji average; (2) very short/absent lower shadow: lowerShadow < ShadowVeryShort average; (3) non-short upper shadow: upperShadow > ShadowVeryShort average (open/close at the low with an upper shadow).

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Gravestone Doji detected — a potential reversal; direction (bullish/bearish) must be read from the prevailing trend, which this function does not check |

**Watch out.**
- Does not verify the prior trend that determines the pattern's bullish/bearish meaning.
- Bulkowski's testing found the bearish reversal traders expect actually shows up only 51% of the time — essentially random — and it ranks 77th of 103 patterns for post-breakout performance. (thepatternsite.com)

**See also.** `CDLDOJI`, `CDLDRAGONFLYDOJI`, `CDLLONGLEGGEDDOJI`, `CDLDOJISTAR`

### CDLHAMMER — Hammer

`talib.CDLHAMMER(open, high, low, close)` → ndarray

Single-candle pattern: a small real body at the top of the range with a long lower shadow and little or no upper shadow, sitting at or near the prior candle's low. A hit flags a potential bullish reversal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Hammer detected — a bullish reversal signal that classically assumes a preceding downtrend, unverified by the function |

**Watch out.**
- Does not verify the preceding downtrend that the pattern classically assumes; confirm the trend context yourself.
- Bulkowski's testing found the Hammer reverses a preceding downtrend about 60% of the time — in his words "not far from random (50%)" — and it ranks a modest 65th of 103 patterns for post-breakout performance. (thepatternsite.com)

**See also.** `CDLINVERTEDHAMMER`, `CDLHANGINGMAN`, `CDLTAKURI`

### CDLHANGINGMAN — Hanging Man

`talib.CDLHANGINGMAN(open, high, low, close)` → ndarray

Single candle with a small real body, a long lower shadow, and little/no upper shadow, sitting at or near the highs of the prior candle. Bearish reversal signal. A hit is a bearish reversal signal (meaningful at the top of an uptrend).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Hanging Man pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding uptrend that the pattern classically assumes; confirm the trend context yourself.
- Bulkowski's testing found this acts as a bullish continuation 59% of the time — the opposite of the bearish-reversal reading it's named for ("near random") — and it ranks 87th of 103 patterns for post-breakout performance. (thepatternsite.com)

**See also.** `CDLHAMMER`, `CDLINVERTEDHAMMER`, `CDLSHOOTINGSTAR`, `CDLTAKURI`

### CDLHARAMI — Harami Pattern

`talib.CDLHARAMI(open, high, low, close)` → ndarray

Two-candle pattern: a long real body followed by a short real body contained within the first candle's real body. A reversal signal whose direction is the opposite of the first candle's color.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Harami: a small real body forms inside the prior long white candle — momentum stalling after an advance |
| -80 | Bearish Harami, weaker variant: one or both of the small body's edges line up exactly with the ends of the long white candle's body |
| 0 | No pattern |
| 80 | Bullish Harami, weaker variant: one or both of the small body's edges line up exactly with the ends of the long black candle's body |
| 100 | Bullish Harami: a small real body forms inside the prior long black candle — momentum stalling after a decline |

**Watch out.**
- Does not verify the prior trend (downtrend for bullish, uptrend for bearish) that the reversal signal assumes.
- Bulkowski's testing found the bearish Harami actually acts as a bullish CONTINUATION 53% of the time — more often than it reverses the prior uptrend — rating the pattern "near random" overall (rank 72 of 103). (thepatternsite.com)

**See also.** `CDLHARAMICROSS`, `CDLENGULFING`

### CDLHARAMICROSS — Harami Cross Pattern

`talib.CDLHARAMICROSS(open, high, low, close)` → ndarray

A two-candle reversal pattern: a long real body followed by a doji whose real body is contained within the first candle's real body (the doji variant of the Harami). Bullish after a black first candle, bearish after a white first candle.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Harami Cross: a doji forms inside the prior long white candle — indecision after an advance, a sharper warning than a plain Harami |
| -80 | Bearish Harami Cross, weaker variant: one or both of the doji's edges line up exactly with the ends of the long white candle's body |
| 0 | No pattern |
| 80 | Bullish Harami Cross, weaker variant: one or both of the doji's edges line up exactly with the ends of the long black candle's body |
| 100 | Bullish Harami Cross: a doji forms inside the prior long black candle — indecision after a decline, a sharper warning than a plain Harami |

**Watch out.**
- Does not verify the prior trend (downtrend for bullish, uptrend for bearish) that the reversal signal assumes.
- Bulkowski's testing found the bearish Harami Cross behaves opposite its textbook label even more strongly than the plain Harami: it acts as a bullish CONTINUATION 57% of the time rather than a bearish reversal, and the bullish Harami Cross likewise fails to reverse the downtrend 55% of the time. (thepatternsite.com)

**See also.** `CDLHARAMI`, `CDLDOJI`

### CDLHIGHWAVE — High-Wave Candle

`talib.CDLHIGHWAVE(open, high, low, close)` → ndarray

Single-candle pattern: a short real body with both a very long upper and a very long lower shadow. Signals market indecision; the output sign reports only candle color, not a bullish/bearish direction. A hit marks indecision (long-legged candle); not directional - sign encodes only the candle's color.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle at index i. Hit when all hold: (1) short real body: real body < the BodyShort average; (2) very long upper shadow: upper shadow > the ShadowVeryLong average; (3) very long lower shadow: lower shadow > the ShadowVeryLong average. No color, gap, or trend condition.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | High-Wave candle, black (close < open): sharp indecision after a volatile session; the sign marks the candle's color only, not a bullish/bearish call |
| 0 | No pattern |
| 100 | High-Wave candle, white (close >= open): sharp indecision after a volatile session; the sign marks the candle's color only, not a bullish/bearish call |

**Watch out.**
- Bulkowski's testing found the High-Wave candle acts as a reversal only 51% of the time — statistically indistinguishable from random — which he notes actually agrees with the pattern's theoretical meaning of pure indecision. (thepatternsite.com)

**See also.** `CDLLONGLEGGEDDOJI`, `CDLSPINNINGTOP`, `CDLRICKSHAWMAN`, `CDLDOJI`

### CDLHIKKAKE — Hikkake Pattern

`talib.CDLHIKKAKE(open, high, low, close)` → ndarray

A 3-bar pattern: an inside bar followed by a false breakout, optionally later confirmed by a follow-through bar. Signals a bullish or bearish reversal/continuation depending on the breakout direction. A false-breakout setup: positive = bullish, negative = bearish; magnitude 200 flags the confirming bar.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -200 | Bearish Hikkake confirmed: within 3 bars, a close below the inside bar's low validates the trap and the move lower |
| -100 | Bearish Hikkake — a false upside breakout from a tight, inside-bar range traps buyers before price turns back down |
| 0 | No pattern on this bar; a setup may still be awaiting confirmation |
| 100 | Bullish Hikkake — a false downside breakout from a tight, inside-bar range traps sellers before price turns back up |
| 200 | Bullish Hikkake confirmed: within 3 bars, a close above the inside bar's high validates the trap and the move higher |

**Watch out.**
- The name comes from the Japanese word for a deceptive move or "trap" — fitting, since the pattern exists to catch traders acting on a false breakout. Bulkowski's testing of the confirmed pattern found the trap itself barely beats a coin flip: the bullish variant continues as expected only 52% of the time and the bearish variant exactly 50% ("random"), both ranking in the bottom fifth (83rd-84th of 105) for post-breakout performance. (thepatternsite.com)
- A bar that is both a new setup and the confirmation of an earlier one reports the new setup; the earlier one ends unconfirmed.

**See also.** `CDLHIKKAKEMOD`, `CDLHARAMI`

### CDLHIKKAKEMOD — Modified Hikkake Pattern

`talib.CDLHIKKAKEMOD(open, high, low, close)` → ndarray

A four-candle pattern: two successively narrower inside bars, then a breakout bar, with the second candle closing near one extreme of its range. Bullish or bearish reversal signal. Bullish (+) or bearish (-) reversal; per the code's note it is significant in a downtrend (bull) or uptrend (bear), context the code does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -200 | Bearish Modified Hikkake confirmed: within 3 bars, a close below the last inside bar's low confirms the reversal lower |
| -100 | Bearish Modified Hikkake — a false upside breakout traps buyers, warning that the uptrend may be topping out |
| 0 | No pattern on this bar; a setup may still be awaiting confirmation |
| 100 | Bullish Modified Hikkake — a false downside breakout traps sellers, warning that the downtrend may be bottoming out |
| 200 | Bullish Modified Hikkake confirmed: within 3 bars, a close above the last inside bar's high confirms the reversal higher |

**Watch out.**
- Does not verify the prior trend (downtrend for bullish, uptrend for bearish) that this reversal pattern assumes.
- A bar that is both a new setup and the confirmation of an earlier one reports the new setup; the earlier one ends unconfirmed.

**See also.** `CDLHIKKAKE`

### CDLHOMINGPIGEON — Homing Pigeon

`talib.CDLHOMINGPIGEON(open, high, low, close)` → ndarray

Two-candle pattern: a long black candle followed by a small black candle whose real body sits inside the prior body. A hit signals a bullish reversal, most meaningful in a downtrend, which the code does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two candles at i-1 and i. Both black: close[i-1] < open[i-1] and close[i] < open[i]. First body long: realbody[i-1] > BodyLong average. Second body short: realbody[i] <= BodyShort average. Second body contained by first: open[i] < open[i-1] and close[i] > close[i-1].

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Homing Pigeon detected — a bullish reversal signal, most meaningful after a downtrend (unverified by the function) |

**Watch out.**
- Does not verify the preceding downtrend that the bullish reversal classically assumes.
- Despite the bullish-reversal label, Bulkowski's testing found this behaves as a bearish continuation 56% of the time — "near random" by his own description — though its overall post-breakout performance rank (21st of 103) is comparatively strong. (thepatternsite.com)

**See also.** `CDLHARAMI`, `CDLMATCHINGLOW`

### CDLIDENTICAL3CROWS — Identical Three Crows

`talib.CDLIDENTICAL3CROWS(open, high, low, close)` → ndarray

A three-candle bearish reversal pattern: three consecutive declining black candles, each with a very short (or no) lower shadow, where each candle after the first opens at or very near the prior candle's close. A hit signals a bearish reversal (pattern is always bearish).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Identical Three Crows pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding uptrend that the bearish reversal classically assumes.
- Does not require the three bodies to be equal in size; 'identical' refers only to each candle opening at or near the previous candle's close.
- Rare in Bulkowski's tests: he ranks it 83rd of 103 patterns by how often it occurs (Identical Three Crows). It fires more often in crypto: 180 times in about 16,000 daily bars.

**See also.** `CDL3BLACKCROWS`, `CDL2CROWS`

### CDLINNECK — In-Neck Pattern

`talib.CDLINNECK(open, high, low, close)` → ndarray

A two-candle in-neck pattern: a long black candle followed by a white candle that opens below the prior low and closes just barely into the prior body (near the prior close). It is a bearish continuation signal. A hit signals bearish continuation (the down move is expected to resume).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two candles. First: black (close1 < open1) with a long real body (realbody > candleaverage(BodyLong)). Second: white (close2 >= open2), opens below the first candle's low (open2 < low1), and closes slightly into the first body: close2 >= close1 AND close2 <= close1 + candleaverage(Equal). No prior-trend check is performed.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | In-Neck pattern detected: bearish continuation |
| 0 | No pattern |

**Watch out.**
- Does not verify the preceding downtrend that this bearish continuation pattern assumes.
- Bulkowski's testing found the bearish continuation holds only 53% of the time — "near random" — though its overall post-breakout performance still ranks a strong 17th of 103. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 62nd of 103 patterns by how often it occurs (In Neck), and it fires 9 times in about 16,000 daily crypto bars.

**See also.** `CDLONNECK`, `CDLTHRUSTING`, `CDLMATCHINGLOW`

### CDLINVERTEDHAMMER — Inverted Hammer

`talib.CDLINVERTEDHAMMER(open, high, low, close)` → ndarray

Single-candle pattern: a small real body with a long upper shadow and little-to-no lower shadow that gaps down from the prior candle. A hit flags a potential bullish reversal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Inverted Hammer detected — a bullish reversal signal that classically assumes a preceding downtrend, unverified by the function |

**Watch out.**
- Does not verify the preceding downtrend that the pattern classically assumes; it only checks the gap down from the immediately preceding candle.
- Despite the bullish-reversal label, Bulkowski's testing found this actually behaves as a bearish continuation 65% of the time — yet its overall post-breakout performance rank (6th of 103) is among the best of all candlestick patterns he studied. (thepatternsite.com)

**See also.** `CDLHAMMER`, `CDLSHOOTINGSTAR`, `CDLHANGINGMAN`

### CDLKICKING — Kicking

`talib.CDLKICKING(open, high, low, close)` → ndarray

Two-candle pattern of two opposite-color marubozu (long bodies with very short shadows) separated by a price gap. A reversal signal whose direction is set by the second candle's color.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Kicking: the second (gapping) marubozu closed black |
| 0 | No pattern |
| 100 | Bullish Kicking: the second (gapping) marubozu closed white |

**Watch out.**
- Bulkowski's testing found Kicking reverses only 53% (bullish) / 54% (bearish) of the time, both "near random". (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks the bullish form 100th and the bearish 102nd of 103 patterns by how often they occur (bullish, bearish).

**See also.** `CDLKICKINGBYLENGTH`, `CDLMARUBOZU`, `CDLGAPSIDESIDEWHITE`

### CDLKICKINGBYLENGTH — Kicking - bull/bear determined by the longer marubozu

`talib.CDLKICKINGBYLENGTH(open, high, low, close)` → ndarray

A two-candle pattern of two opposite-color marubozu (long body, very short shadows on both ends) separated by a gap. A strong directional/reversal signal whose bull/bear bias is set by the longer of the two marubozu.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Kicking by Length: the longer of the two marubozu (the first, when both are as long) closed black |
| 0 | No pattern |
| 100 | Bullish Kicking by Length: the longer of the two marubozu (the first, when both are as long) closed white |

**Watch out.**
- Rare: it fires on the same bars as `CDLKICKING`, so a few years of one symbol's daily bars may show none. Bulkowski ranks Kicking's bullish form 100th and bearish 102nd of 103 patterns by how often they occur (bullish, bearish).

**See also.** `CDLKICKING`, `CDLMARUBOZU`, `CDLGAPSIDESIDEWHITE`

### CDLLADDERBOTTOM — Ladder Bottom

`talib.CDLLADDERBOTTOM(open, high, low, close)` → ndarray

Five-candle bullish reversal pattern: three consecutively lower black candles, a fourth black candle with a non-very-short upper shadow, then a white candle that opens above the prior open and closes above the prior high. A hit is a bullish reversal signal, most meaningful after a downtrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Ladder Bottom detected — a bullish reversal signal, most meaningful after a downtrend (unverified by the function) |

**Watch out.**
- Does not verify the preceding downtrend that this bullish reversal classically assumes.
- Bulkowski's testing found this reverses a downtrend only 56% of the time ("near random"), ranking 41st of 103 patterns for overall performance. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 80th of 103 patterns by how often it occurs (Ladder Bottom), and it fires 3 times in about 16,000 daily crypto bars.

**See also.** `CDL3BLACKCROWS`, `CDLMATCHINGLOW`, `CDLBREAKAWAY`

### CDLLONGLEGGEDDOJI — Long Legged Doji

`talib.CDLLONGLEGGEDDOJI(open, high, low, close)` → ndarray

Single-candle doji (open ~ close) with at least one long shadow. Signals market indecision, not a directional bias. Marks indecision/uncertainty; not inherently bullish or bearish despite the positive sign.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle. Hit when: real body <= BodyDoji average (doji body) AND (lower shadow > ShadowLong average OR upper shadow > ShadowLong average), i.e. at least one long shadow.

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Long-legged doji detected — signals market indecision, not a directional (bullish/bearish) bias |

**Watch out.**
- Only one long shadow (upper or lower) is required, whereas the classic pattern shows both long upper and lower shadows.
- Bulkowski's testing found this continues in the direction of the prior trend only 51% of the time — statistically random — and ranks 37th of 103 patterns overall; in his words, "it means nothing." (thepatternsite.com)

**See also.** `CDLDOJI`, `CDLGRAVESTONEDOJI`, `CDLDRAGONFLYDOJI`, `CDLRICKSHAWMAN`

### CDLLONGLINE — Long Line Candle

`talib.CDLLONGLINE(open, high, low, close)` → ndarray

A single-candle pattern: a long real body with short upper and short lower shadow. The signal direction follows the candle color (bullish if white, bearish if black). Signals strong directional conviction on the bar. Not intrinsically a reversal or continuation signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Black long-line candle (long body, short shadows) |
| 0 | No pattern |
| 100 | White long-line candle (long body, short shadows) |

**See also.** `CDLSHORTLINE`, `CDLCLOSINGMARUBOZU`, `CDLMARUBOZU`, `CDLLONGLEGGEDDOJI`

### CDLMARUBOZU — Marubozu

`talib.CDLMARUBOZU(open, high, low, close)` → ndarray

Single candle with a long real body and no/very-short upper and lower shadows, so open and close sit at the range extremes. Bullish (white) or bearish (black) reversal/strength signal per the body color.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle at i. Match when: realbody(i) > BodyLong average AND upperShadow(i) < ShadowVeryShort average AND lowerShadow(i) < ShadowVeryShort average. If matched emit candlecolor(i)*100 (+100 white when close>=open, -100 black when close<open); else 0.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Black marubozu — close near the low with no shadows, signaling strong selling pressure |
| 0 | No pattern |
| 100 | White marubozu — close near the high with no shadows, signaling strong buying pressure |

**Watch out.**
- Despite the shape's strong-conviction reputation, Bulkowski's testing found a Marubozu continues in its expected direction only about 53% (black) to 56% (white) of the time — both "near random." (thepatternsite.com)

**See also.** `CDLCLOSINGMARUBOZU`, `CDLLONGLINE`, `CDLBELTHOLD`

### CDLMATCHINGLOW — Matching Low

`talib.CDLMATCHINGLOW(open, high, low, close)` → ndarray

A two-candle pattern of two consecutive black (bearish) candles with equal closes (within a tolerance). Treated as a bullish reversal signal. A hit signals a potential bullish reversal (shared support close after two down candles).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two candles i-1, i. Candle i-1: black (close<open). Candle i: black (close<open). Equal closes: close[i-1]-E <= close[i] <= close[i-1]+E, where E = the Equal average. No shadow, body-size, or gap conditions are checked.

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Matching Low detected — bullish reversal signal (shared support close after two black candles) |

**Watch out.**
- The bullish-reversal reading assumes a prior downtrend, which is not verified.
- Although classically read as a bullish reversal (and TA-Lib only emits +100), Bulkowski's testing found it actually acts as a bearish continuation 61% of the time — even so, it still ranks a strong 8th of 103 patterns for overall performance. (thepatternsite.com)

**See also.** `CDLHOMINGPIGEON`

### CDLMATHOLD — Mat Hold

`talib.CDLMATHOLD(open, high, low, close, penetration=0.5)` → ndarray

A five-candle bullish continuation pattern: a long white candle, an upside real-body-gapped small black candle, two more small falling candles that hold within the first body, and a final white candle closing above the reaction days' highs. Signals continuation of the prior uptrend. Hit = bullish continuation of the existing uptrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.5, ≥ 0 — Max fraction of the 1st white body the reaction days (3rd, 4th) may penetrate |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Mat Hold detected — bullish continuation signal |

**Watch out.**
- The colors of the third and fourth (reaction) candles are not checked, although they are classically black.
- The continuation reading assumes a prior uptrend, which is not verified.
- Bulkowski's own dataset contains only 52 Mat Hold occurrences out of 4.7 million candle lines; he explicitly warns the 78% continuation rate he measured "will likely be wrong or at least subject to large change as additional samples become available." (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 93rd of 103 patterns by how often it occurs (Mat Hold), and it fires once in about 16,000 daily crypto bars.

**See also.** `CDLRISEFALL3METHODS`, `CDLXSIDEGAP3METHODS`

### CDLMORNINGDOJISTAR — Morning Doji Star

`talib.CDLMORNINGDOJISTAR(open, high, low, close, penetration=0.3)` → ndarray

A three-candle bullish reversal pattern: a long black candle, then a doji that gaps down, then a white candle closing well up into the first candle's body. It is the doji-star variant of the morning star. A hit (+100) signals a bullish reversal; most meaningful after a downtrend, which this function does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.3, ≥ 0 — Fraction of the 1st candle's real body the 3rd close must exceed above close[i-2]; larger values demand deeper penetration into the black body |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Morning Doji Star detected — bullish reversal signal |

**Watch out.**
- The gap-down is measured between the candles' real bodies, not between their high/low ranges.
- A prior downtrend is not verified.
- Rare in Bulkowski's tests: he ranks it 78th of 103 patterns by how often it occurs (Morning Doji Star). It fires more often in crypto: 19 times in about 16,000 daily bars.

**See also.** `CDLMORNINGSTAR`, `CDLEVENINGDOJISTAR`, `CDLEVENINGSTAR`, `CDLDOJISTAR`

### CDLMORNINGSTAR — Morning Star

`talib.CDLMORNINGSTAR(open, high, low, close, penetration=0.3)` → ndarray

A three-candle bottom-reversal pattern: a long black candle, a small-bodied star gapping down, then a white candle closing well up into the first candle's body. Bullish reversal signal. A hit signals a bullish reversal (most meaningful after a downtrend, which the code does not check).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInPenetration` → `penetration` | real, default 0.3, ≥ 0 — Fraction of the 1st candle's body the 3rd close must exceed above the 1st close; larger = deeper penetration required |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Morning Star detected — bullish (bottom) reversal signal |

**Watch out.**
- The gap-down is measured between the candles' real bodies, not between their high/low ranges.
- A prior downtrend is not verified.
- Bulkowski ranks the Morning Star unusually high — 6th of 103 for reversal rate (78%) and 12th of 103 for overall post-breakout performance — one of the few classic candle patterns whose textbook reputation his statistics confirm rather than debunk. (thepatternsite.com)

**See also.** `CDLMORNINGDOJISTAR`, `CDLEVENINGSTAR`, `CDLABANDONEDBABY`, `CDLDOJISTAR`

### CDLONNECK — On-Neck Pattern

`talib.CDLONNECK(open, high, low, close)` → ndarray

A two-candle on-neck pattern: a long black candle followed by a white candle that opens below the prior candle's low and closes right at that low. Bearish continuation signal. A hit is bearish (bearish continuation); the code does not verify the assumed prior downtrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two candles. 1st: black (close<open) with long real body (realbody > BodyLong average). 2nd: white (close>=open); open < prior low; close within the Equal band of the prior low, i.e. (prior_low - EqualAvg) <= close2 <= (prior_low + EqualAvg).

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | On-Neck pattern detected: bearish continuation |
| 0 | No pattern |

**Watch out.**
- The bearish-continuation reading assumes a prior downtrend, which is not verified.
- Bulkowski's testing found the bearish continuation holds only 56% of the time, which he explicitly calls "near random." (thepatternsite.com)

**See also.** `CDLINNECK`, `CDLTHRUSTING`, `CDLCOUNTERATTACK`

### CDLPIERCING — Piercing Pattern

`talib.CDLPIERCING(open, high, low, close)` → ndarray

Two-candle pattern: a long black candle followed by a long white candle that opens below the prior low and closes back above the midpoint of the prior black body. Bullish reversal signal. A hit (+100) is a bullish reversal signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Piercing pattern detected — bullish reversal signal |

**Watch out.**
- A prior downtrend is not verified.

**See also.** `CDLDARKCLOUDCOVER`, `CDLENGULFING`, `CDLMORNINGSTAR`

### CDLRICKSHAWMAN — Rickshaw Man

`talib.CDLRICKSHAWMAN(open, high, low, close)` → ndarray

Single-candle doji with two long shadows whose body sits near the midpoint of the high-low range. It is a neutral indecision signal, not a directional (bullish/bearish) reversal. A hit marks market indecision/uncertainty; neutral, neither bullish nor bearish.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Rickshaw Man detected — neutral indecision signal, not a directional (bullish/bearish) bias |

**Watch out.**
- Bulkowski's verdict: "The rickshaw man candle may look pretty on the chart but it has no investment implications that I have been able to find" — his testing shows it continues only 51% of the time, statistically random. (thepatternsite.com)

**See also.** `CDLLONGLEGGEDDOJI`, `CDLDOJI`, `CDLHIGHWAVE`

### CDLRISEFALL3METHODS — Rising/Falling Three Methods

`talib.CDLRISEFALL3METHODS(open, high, low, close)` → ndarray

A five-candle continuation pattern: a long candle, three small counter-color candles that stay partly within the first candle's high-low range, then a long same-color candle that resumes the trend. Bullish (rising) or bearish (falling) continuation signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Falling Three Methods: candle 1 is black — bearish continuation |
| 0 | No pattern |
| 100 | Rising Three Methods: candle 1 is white — bullish continuation |

**Watch out.**
- Only the three-small-candle variant is detected; the classic pattern allowing two or more small candles is not supported.
- The middle candles need only partially overlap the first candle's range, not be fully contained within it.
- The prior trend the continuation reading assumes is not verified.
- Bulkowski's testing found Rising Three Methods continues 74% of the time and Falling Three Methods 71%, both as classically labeled, but he flags both samples as too thin to trust and left Falling Three Methods out of his book. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks Rising Three Methods 88th and Falling Three Methods 91st of 103 patterns by how often they occur (rising, falling), and it fires 12 times in about 16,000 daily crypto bars.

**See also.** `CDLXSIDEGAP3METHODS`, `CDL3INSIDE`, `CDL3OUTSIDE`

### CDLSEPARATINGLINES — Separating Lines

`talib.CDLSEPARATINGLINES(open, high, low, close)` → ndarray

A two-candle continuation pattern: the second candle opposes the first in color, opens at the same price as the first, and is a long-bodied belt hold. Bullish (white second candle) or bearish (black second candle) continuation signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** Two consecutive candles i-1, i: (1) opposite colors: color(i-1) == -color(i); (2) same open: open[i-1]-Equal_avg <= open[i] <= open[i-1]+Equal_avg; (3) long body: realbody(i) > BodyLong_avg; (4) belt hold: if i is white, lowershadow(i) < ShadowVeryShort_avg; if i is black, uppershadow(i) < ShadowVeryShort_avg.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Separating Lines: the second candle (belt hold) closed black |
| 0 | No pattern |
| 100 | Bullish Separating Lines: the second candle (belt hold) closed white |

**Watch out.**
- A prior trend is not verified, nor that the pattern aligns with it.
- Rare in Bulkowski's tests: he ranks the bullish form 76th and the bearish 82nd of 103 patterns by how often they occur (bullish, bearish). It fires more often in crypto: 120 times in about 16,000 daily bars.

**See also.** `CDLBELTHOLD`, `CDLCOUNTERATTACK`

### CDLSHOOTINGSTAR — Shooting Star

`talib.CDLSHOOTINGSTAR(open, high, low, close)` → ndarray

Single-candle pattern: a small real body with a long upper shadow and little-to-no lower shadow that gaps up from the prior candle's real body. Bearish reversal signal. A hit (-100) flags a bearish reversal at the top of an uptrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Shooting Star pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- A preceding uptrend is not verified.
- Bulkowski found this reverses only 59% of the time — "near random," summarized in his words as "this candle looks better than it performs" — ranking 55th of 103 patterns. (thepatternsite.com)

**See also.** `CDLINVERTEDHAMMER`, `CDLHANGINGMAN`, `CDLHAMMER`, `CDLGRAVESTONEDOJI`

### CDLSHORTLINE — Short Line Candle

`talib.CDLSHORTLINE(open, high, low, close)` → ndarray

Single-candle pattern: a short real body with short upper and lower shadows (a small-range candle). Not a directional signal — the output sign encodes candle color, not bullish/bearish sentiment.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle at i, all three: * short real body: real body < the BodyShort average * short upper shadow: upper shadow < the ShadowShort average * short lower shadow: lower shadow < the ShadowShort average If matched: output = candle color * 100 (+100 white, -100 black); else 0.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Black short-line candle (close < open); the sign is the color only, not a bearish call |
| 0 | No pattern |
| 100 | White short-line candle (close >= open); the sign is the color only, not a bullish call |

**See also.** `CDLLONGLINE`, `CDLSPINNINGTOP`, `CDLDOJI`

### CDLSPINNINGTOP — Spinning Top

`talib.CDLSPINNINGTOP(open, high, low, close)` → ndarray

Single-candle pattern: a small real body with both an upper and a lower shadow longer than the body. Signals indecision; the code does not classify it as bullish or bearish.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Formula.** One candle where: upper shadow > real body AND lower shadow > real body AND real body < the BodyShort average. The BodyShort average is the factor-scaled mean body over the prior avgPeriod candles.

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Black spinning top (close < open): indecision; the sign is the color only, not a bearish call |
| 0 | No pattern |
| 100 | White spinning top (close >= open): indecision; the sign is the color only, not a bullish call |

**See also.** `CDLDOJI`, `CDLHIGHWAVE`, `CDLLONGLEGGEDDOJI`

### CDLSTALLEDPATTERN — Stalled Pattern

`talib.CDLSTALLEDPATTERN(open, high, low, close)` → ndarray

A three-candle pattern of three white candles with consecutively higher closes where the third loses momentum (a small body riding on the shoulder of the second's long body). It is a bearish reversal signal of a stalling advance. A hit (-100) is bearish: the uptrend is stalling and may reverse.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Stalled Pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- The pattern classically appears in an uptrend, but this function does not verify a prior uptrend; the caller must confirm it.
- Bulkowski's testing shows this classically-bearish pattern actually acts as a bullish continuation 77% of the time — the reverse of the label — because price tends to close above the pattern's top rather than turning down. (thepatternsite.com)

**See also.** `CDLADVANCEBLOCK`, `CDL3WHITESOLDIERS`, `CDLXSIDEGAP3METHODS`

### CDLSTICKSANDWICH — Stick Sandwich

`talib.CDLSTICKSANDWICH(open, high, low, close)` → ndarray

A three-candle bullish reversal pattern: two black candles (1st and 3rd) sandwiching a white candle, where the 3rd black candle closes at the same level as the 1st (the "bread"). A hit signals a bullish reversal (significant in a downtrend, which the function does not verify).

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Stick Sandwich detected — bullish reversal signal |

**Watch out.**
- Although classically a bullish reversal (and TA-Lib only emits +100), Bulkowski's testing found it actually acts as a bearish continuation 62% of the time — despite that, it still ranks a respectable 14th of 103 patterns for overall performance. (thepatternsite.com)

**See also.** `CDLMATCHINGLOW`, `CDLHOMINGPIGEON`

### CDLTAKURI — Takuri (Dragonfly Doji with very long lower shadow)

`talib.CDLTAKURI(open, high, low, close)` → ndarray

Single-candle pattern: a doji whose open and close sit at the high (no/very short upper shadow) with a very long lower shadow, i.e. a dragonfly doji with an exceptionally long lower shadow. Emitted as a positive signal, but its directional meaning depends on the prevailing trend, which the code does not check. A hit marks a takuri (dragonfly-doji) line; a potential reversal only when read against the trend (typically a bottom/bullish reversal after a downtrend), which the code itself does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Takuri (dragonfly doji with an exceptionally long lower shadow) detected — directional meaning depends on the prevailing trend, which the code does not check |

**See also.** `CDLDRAGONFLYDOJI`, `CDLDOJI`, `CDLHAMMER`, `CDLGRAVESTONEDOJI`

### CDLTASUKIGAP — Tasuki Gap

`talib.CDLTASUKIGAP(open, high, low, close)` → ndarray

A three-candle pattern: a real-body-gapping candle followed by an opposite-color candle that opens inside its body and closes back into the gap without filling it. An upside gap is a bullish continuation signal; a downside gap is a bearish continuation signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish (downside-gap) Tasuki Gap |
| 0 | No pattern |
| 100 | Bullish (upside-gap) Tasuki Gap |

**Watch out.**
- This continuation pattern does not verify the prior trend it classically assumes; the caller must confirm the trend.
- Bulkowski's testing found the downside Tasuki Gap actually acts as a bullish REVERSAL 54% of the time — opposite its textbook bearish-continuation label — while the upside variant does continue as labeled, but only 57% of the time ("near random"). (thepatternsite.com)

**See also.** `CDLGAPSIDESIDEWHITE`, `CDLXSIDEGAP3METHODS`

### CDLTHRUSTING — Thrusting Pattern

`talib.CDLTHRUSTING(open, high, low, close)` → ndarray

A two-candle pattern: a long black candle followed by a white candle that opens below the prior low and closes back into the prior body but below its midpoint. It is a bearish continuation signal. A hit is bearish: the failed white push back into the black body signals continuation of the down move.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Thrusting pattern detected: bearish continuation |
| 0 | No pattern |

**Watch out.**
- The pattern is classically meaningful only in a downtrend, but this function does not verify any prior trend.
- Although the pattern can be read as bullish in an uptrend or when it recurs, this function ignores trend and always reports it as bearish.
- Bulkowski's testing found this classically-bearish continuation pattern actually acts as a bullish reversal 57% of the time — "near random" — though it ranks a strong 15th of 103 patterns for overall performance. (thepatternsite.com)

**See also.** `CDLINNECK`, `CDLONNECK`, `CDLPIERCING`, `CDLCOUNTERATTACK`

### CDLTRISTAR — Tristar Pattern

`talib.CDLTRISTAR(open, high, low, close)` → ndarray

A three-candle pattern of three consecutive doji where the middle doji is a star (its body gaps away from the first). Bullish or bearish reversal signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Bearish Tristar: the middle doji ("star") gaps up from the first, and the top of the third's body stays below the star's; an exhaustion signal warning an uptrend may be topping out |
| 0 | No pattern (or a doji trio without a qualifying star gap) |
| 100 | Bullish Tristar: the middle doji ("star") gaps down from the first, and the bottom of the third's body stays above the star's; an exhaustion signal warning a downtrend may be bottoming out |

**Watch out.**
- This reversal pattern does not verify the prior trend it classically assumes.
- Bulkowski's testing found both Tristar variants reverse only marginally better than chance: bullish 60% of the time (rank 28/103 overall) and bearish just 52% of the time (rank 76/103). Despite the "exhaustion signal" framing, it is one of the weaker reversal signals in his candlestick set. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks the bullish form 79th and the bearish 77th of 103 patterns by how often they occur (bullish, bearish), and it fires 5 times in about 16,000 daily crypto bars.

**See also.** `CDLDOJI`, `CDLDOJISTAR`, `CDLMORNINGDOJISTAR`, `CDLEVENINGDOJISTAR`

### CDLUNIQUE3RIVER — Unique 3 River

`talib.CDLUNIQUE3RIVER(open, high, low, close)` → ndarray

A three-candle bullish reversal pattern: a long black candle, then a black harami candle that makes a lower low, then a small white candle. Signals a potential bullish reversal, ideally in a downtrend (trend not checked by the code). A hit (+100) marks a bullish reversal; significant in a downtrend, which the function does not verify.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | No pattern |
| 100 | Unique 3 River detected — bullish reversal signal |

**Watch out.**
- Although classically a bullish reversal (and TA-Lib only emits +100), Bulkowski's testing found the opposite: it acts as a bearish continuation 60% of the time, ranking 60th of 103 patterns overall. (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 89th of 103 patterns by how often it occurs (Unique Three River Bottom), and it fires 5 times in about 16,000 daily crypto bars.

**See also.** `CDLHARAMI`, `CDLHOMINGPIGEON`, `CDL3INSIDE`

### CDLUPSIDEGAP2CROWS — Upside Gap Two Crows

`talib.CDLUPSIDEGAP2CROWS(open, high, low, close)` → ndarray

A three-candle bearish reversal pattern: a long white candle, then a small black candle gapping up (a gap between the real bodies), then a black candle that engulfs the second candle's real body but still closes above the first candle's close. Signals a bearish reversal. A hit (-100) is a bearish reversal signal, most meaningful in an uptrend.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Upside Gap Two Crows pattern detected: bearish |
| 0 | No pattern |

**Watch out.**
- The pattern classically assumes a prior uptrend, but this function does not verify any trend.
- Although classically a bearish reversal, Bulkowski's testing found this actually acts as a bullish continuation 60% of the time, and even when it does work "the price move is often lousy." (thepatternsite.com)
- Rare: a few years of one symbol's daily bars may show none. Bulkowski ranks it 75th of 103 patterns by how often it occurs (Upside Gap Two Crows).

**See also.** `CDL2CROWS`, `CDLGAPSIDESIDEWHITE`

### CDLXSIDEGAP3METHODS — Upside/Downside Gap Three Methods

`talib.CDLXSIDEGAP3METHODS(open, high, low, close)` → ndarray

A three-candle continuation pattern: two same-color candles separated by a real-body gap, followed by an opposite-color candle that fills into the gap. Bullish (upside) when the first two candles are white, bearish (downside) when they are black.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: candle |

**Output values.**

| Value | Meaning |
| --: | :-- |
| -100 | Downside Gap Three Methods: the first two candles are black — bearish continuation |
| 0 | No pattern |
| 100 | Upside Gap Three Methods: the first two candles are white — bullish continuation |

**Watch out.**
- This continuation pattern does not verify the prior trend it classically assumes; the caller must confirm the trend.
- Bulkowski's testing found BOTH directions of this pattern actually act as reversals more often than not, opposite the classic continuation label: the upside variant reverses bearish 59% of the time, the downside variant reverses bullish 62% of the time. (thepatternsite.com)
- Rare in Bulkowski's tests: he ranks the upside form 85th and the downside 84th of 103 patterns by how often they occur (upside, downside). It fires more often in crypto: 204 times in about 16,000 daily bars.

**See also.** `CDLGAPSIDESIDEWHITE`, `CDLTASUKIGAP`, `CDLRISEFALL3METHODS`
