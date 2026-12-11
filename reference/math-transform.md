# Math Transform — 15 functions

Element-wise math over a vector: trig, log, exp, rounding. One input, one output, no parameters, no warm-up.

Source: <https://ta-lib.org/functions/#math-transform> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ACOS](#acos) | Element-wise arc cosine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [ASIN](#asin) | Element-wise arcsine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [ATAN](#atan) | Element-wise arctangent of the input series. | real | 1 | start-indep. | 0.4.0 |
| [CEIL](#ceil) | Element-wise ceiling (round up to the nearest integer) of the input series. | real | 1 | start-indep. | 0.4.0 |
| [COS](#cos) | Element-wise cosine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [COSH](#cosh) | Element-wise hyperbolic cosine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [EXP](#exp) | Element-wise base-e exponential of the input series. | real | 1 | start-indep. | 0.4.0 |
| [FLOOR](#floor) | Element-wise floor (round down to the nearest integer) of the input series. | real | 1 | start-indep. | 0.4.0 |
| [LN](#ln) | Element-wise natural logarithm of the input series. | real | 1 | start-indep. | 0.4.0 |
| [LOG10](#log10) | Element-wise base-10 logarithm of the input series. | real | 1 | start-indep. | 0.4.0 |
| [SIN](#sin) | Element-wise sine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [SINH](#sinh) | Element-wise hyperbolic sine of the input series. | real | 1 | start-indep. | 0.4.0 |
| [SQRT](#sqrt) | Element-wise square root of the input series. | real | 1 | start-indep. | 0.4.0 |
| [TAN](#tan) | Element-wise tangent of the input series. | real | 1 | start-indep. | 0.4.0 |
| [TANH](#tanh) | Element-wise hyperbolic tangent of the input series. | real | 1 | start-indep. | 0.4.0 |

\* not yet in ta-lib-python 0.8.4.

## Details

### ACOS — Vector Trigonometric ACos

`talib.ACOS(real)` → ndarray

Element-wise arc cosine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = acos(inReal[i])

**Watch out.**
- Outside [-1, 1] there is no angle whose cosine is that value, so those elements come out NaN.

**See also.** `COS`, `ASIN`, `ATAN`

### ASIN — Vector Trigonometric ASin

`talib.ASIN(real)` → ndarray

Element-wise arcsine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = asin(inReal[i])

**Watch out.**
- Outside [-1, 1] there is no angle whose sine is that value, so those elements come out NaN.

**See also.** `ACOS`, `ATAN`, `SIN`, `COS`

### ATAN — Vector Trigonometric ATan

`talib.ATAN(real)` → ndarray

Element-wise arctangent of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** outReal[i] = atan(inReal[i]) (radians, range (-pi/2, pi/2))

**See also.** `TAN`, `ACOS`, `ASIN`

### CEIL — Vector Ceil

`talib.CEIL(real)` → ndarray

Element-wise ceiling (round up to the nearest integer) of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outReal[i] = ceil(inReal[i])

**See also.** `FLOOR`

### COS — Vector Trigonometric Cos

`talib.COS(real)` → ndarray

Element-wise cosine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** outReal[i] = cos(inReal[i])

**See also.** `ACOS`, `SIN`, `TAN`, `COSH`

### COSH — Vector Trigonometric Cosh

`talib.COSH(real)` → ndarray

Element-wise hyperbolic cosine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = cosh(inReal[i]) = (e^inReal[i] + e^-inReal[i]) / 2

**Watch out.**
- An input beyond about 710.48 in magnitude has a result too large for a double, so those elements come out positive infinity.

**See also.** `SINH`, `TANH`, `COS`

### EXP — Vector Arithmetic Exp

`talib.EXP(real)` → ndarray

Element-wise base-e exponential of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = exp(inReal[i]) = e^inReal[i]

**Watch out.**
- An input above about 709.78 has a result too large for a double, so those elements come out positive infinity.

**See also.** `LN`, `SQRT`

### FLOOR — Vector Floor

`talib.FLOOR(real)` → ndarray

Element-wise floor (round down to the nearest integer) of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outReal[i] = floor(inReal[i])

**See also.** `CEIL`

### LN — Vector Log Natural

`talib.LN(real)` → ndarray

Element-wise natural logarithm of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = log(inReal[i])

**Watch out.**
- The logarithm is defined only for positive values: a negative input gives NaN, and a zero input gives negative infinity.

**See also.** `LOG10`, `EXP`, `SQRT`

### LOG10 — Vector Log10

`talib.LOG10(real)` → ndarray

Element-wise base-10 logarithm of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = log10(inReal[i])

**Watch out.**
- The logarithm is defined only for positive values: a negative input gives NaN, and a zero input gives negative infinity.

**See also.** `LN`, `EXP`

### SIN — Vector Trigonometric Sin

`talib.SIN(real)` → ndarray

Element-wise sine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** outReal[i] = sin(inReal[i])

**See also.** `COS`, `TAN`, `ASIN`

### SINH — Vector Trigonometric Sinh

`talib.SINH(real)` → ndarray

Element-wise hyperbolic sine of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan, transcendental |

**Formula.** outReal[i] = sinh(inReal[i])

**Watch out.**
- An input beyond about 710.48 in magnitude has a result too large for a double, so those elements come out positive or negative infinity.

**See also.** `COSH`, `TANH`

### SQRT — Vector Square Root

`talib.SQRT(real)` → ndarray

Element-wise square root of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan |

**Formula.** outReal[i] = sqrt(inReal[i])

**Watch out.**
- A negative input has no real square root, so those elements come out NaN. A zero input gives 0.

**See also.** `LN`, `EXP`

### TAN — Vector Trigonometric Tan

`talib.TAN(real)` → ndarray

Element-wise tangent of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** outReal[i] = tan(inReal[i])

**See also.** `ATAN`, `SIN`, `COS`, `TANH`

### TANH — Vector Trigonometric Tanh

`talib.TANH(real)` → ndarray

Element-wise hyperbolic tangent of the input series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** outReal[i] = tanh(inReal[i])

**See also.** `SINH`, `COSH`, `TAN`
