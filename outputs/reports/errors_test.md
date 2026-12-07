# Error report — test, negated sentences, bi_neg vs bi

Negated sentences: 373. Accuracy: bi 79.1%, bi_neg 81.5%.

| Group | Sentences |
| --- | --- |
| fixed_by_marking | 23 |
| broken_by_marking | 14 |
| both_wrong | 55 |

## fixed by marking

### `te01131`
> with a story as bizarre and mysterious as this , you do n't want to be worrying about whether the ineffectual broomfield is going to have the courage to knock on that door

- Gold **negative** · bi: positive (p+ 0.54) · bi_neg: negative (p+ 0.40)
- Marked: `with a story as bizarre and mysterious as this , you do n't NOT_want NOT_to NOT_be NOT_worrying NOT_about NOT_whether NOT_the NOT_ineffectual NOT_broomfield NOT_is NOT_going NOT_to NOT_have NOT_the NOT_courage NOT_to NOT_knock NOT_on NOT_that NOT_door`
- Strongest features: `n't` +0.56, `NOT_to` +0.41, `NOT_about` +0.30, `do` +0.27, `as` +0.26
- Why: _(write the explanation here)_

### `te00672`
> if nothing else , this movie introduces a promising , unusual kind of psychological horror

- Gold **positive** · bi: negative (p+ 0.45) · bi_neg: positive (p+ 0.61)
- Marked: `if nothing NOT_else , this movie introduces a promising , unusual kind of psychological horror`
- Strongest features: `, this` +0.50, `,` +0.42, `unusual` +0.39, `NOT_else` +0.33, `if` +0.25
- Why: _(write the explanation here)_

### `te00006`
> acting , particularly by tambor , almost makes `` never again '' worthwhile , but lrb writer director rrb schaeffer should follow his titular advice

- Gold **negative** · bi: positive (p+ 0.53) · bi_neg: negative (p+ 0.44)
- Marked: `acting , particularly by tambor , almost makes `` never NOT_again NOT_'' NOT_worthwhile , but lrb writer director rrb schaeffer should follow his titular advice`
- Strongest features: `advice` +0.51, `almost` +0.24, `rrb` +0.14, `by` +0.13, `NOT_again NOT_''` +0.12
- Why: _(write the explanation here)_

### `te00575`
> i 'm not suggesting that you actually see it , unless you 're the kind of person who has seen every wim wenders film of the '70s

- Gold **negative** · bi: positive (p+ 0.57) · bi_neg: negative (p+ 0.40)
- Marked: `i 'm not NOT_suggesting NOT_that NOT_you NOT_actually NOT_see NOT_it , unless you 're the kind of person who has seen every wim wenders film of the '70s`
- Strongest features: `unless` +0.46, `every` +0.37, `NOT_it` +0.32, `kind of` +0.29, `unless you` +0.26
- Why: _(write the explanation here)_

### `te01177`
> blessed with immense physical prowess he may well be , but ahola is simply not an actor

- Gold **negative** · bi: positive (p+ 0.58) · bi_neg: negative (p+ 0.46)
- Marked: `blessed with immense physical prowess he may well be , but ahola is simply not NOT_an NOT_actor`
- Strongest features: `not NOT_an` +0.53, `NOT_an` +0.53, `well be` +0.39, `ahola` +0.30, `prowess` +0.27
- Why: _(write the explanation here)_

## broken by marking

### `te01041`
> it 's not so much enjoyable to watch as it is enlightening to listen to new sides of a previous reality , and to visit with some of the people who were able to make an impact in the theater world

- Gold **positive** · bi: positive (p+ 0.66) · bi_neg: negative (p+ 0.27)
- Marked: `it 's not NOT_so NOT_much NOT_enjoyable NOT_to NOT_watch NOT_as NOT_it NOT_is NOT_enlightening NOT_to NOT_listen NOT_to NOT_new NOT_sides NOT_of NOT_a NOT_previous NOT_reality , and to visit with some of the people who were able to make an impact in the theater world`
- Strongest features: `were` +0.60, `NOT_much` +0.47, `to make` +0.44, `NOT_to` +0.35, `the theater` +0.31
- Why: _(write the explanation here)_

### `te01230`
> windtalkers blows this way and that , but there 's no mistaking the filmmaker in the tall grass , true to himself

- Gold **positive** · bi: positive (p+ 0.52) · bi_neg: negative (p+ 0.46)
- Marked: `windtalkers blows this way and that , but there 's no NOT_mistaking NOT_the NOT_filmmaker NOT_in NOT_the NOT_tall NOT_grass , true to himself`
- Strongest features: `no` +0.85, `windtalkers` +0.42, `but there` +0.39, `there 's` +0.36, `to` +0.26
- Why: _(write the explanation here)_

### `te00086`
> truth to tell , if you 've seen more than half a dozen horror films , there 's nothing here you have n't seen before

- Gold **negative** · bi: negative (p+ 0.35) · bi_neg: positive (p+ 0.56)
- Marked: `truth to tell , if you 've seen more than half a dozen horror films , there 's nothing NOT_here NOT_you NOT_have n't NOT_seen NOT_before`
- Strongest features: `NOT_you` +0.60, `to tell` +0.43, `films` +0.37, `you` +0.37, `,` +0.31
- Why: _(write the explanation here)_

### `te01309`
> it 's all very cute , though not terribly funny if you 're more than six years old

- Gold **positive** · bi: positive (p+ 0.62) · bi_neg: negative (p+ 0.35)
- Marked: `it 's all very cute , though not NOT_terribly NOT_funny NOT_if NOT_you NOT_'re NOT_more NOT_than NOT_six NOT_years NOT_old`
- Strongest features: `NOT_funny` +0.89, `NOT_more NOT_than` +0.36, `all` +0.30, `'s all` +0.25, `not` +0.20
- Why: _(write the explanation here)_

### `te00629`
> there 's no denying the physically spectacular qualities of the film or the emotional integrity of the performances

- Gold **positive** · bi: positive (p+ 0.69) · bi_neg: negative (p+ 0.45)
- Marked: `there 's no NOT_denying NOT_the NOT_physically NOT_spectacular NOT_qualities NOT_of NOT_the NOT_film NOT_or NOT_the NOT_emotional NOT_integrity NOT_of NOT_the NOT_performances`
- Strongest features: `no` +0.81, `NOT_or` +0.63, `NOT_of` +0.42, `there 's` +0.35, `NOT_the` +0.33
- Why: _(write the explanation here)_

## both wrong

### `te01096`
> it 's never a good sign when a film 's star spends the entirety of the film in a coma

- Gold **negative** · bi: positive (p+ 0.76) · bi_neg: positive (p+ 0.72)
- Marked: `it 's never NOT_a NOT_good NOT_sign NOT_when NOT_a NOT_film NOT_'s NOT_star NOT_spends NOT_the NOT_entirety NOT_of NOT_the NOT_film NOT_in NOT_a NOT_coma`
- Strongest features: `NOT_film` +0.97, `'s never` +0.54, `NOT_a NOT_film` +0.30, `never NOT_a` +0.16, `NOT_the NOT_film` +0.14
- Why: _(write the explanation here)_

### `te00360`
> the film 's greatest asset is how much it 's not just another connect the dots , spy on the run picture

- Gold **positive** · bi: negative (p+ 0.24) · bi_neg: negative (p+ 0.17)
- Marked: `the film 's greatest asset is how much it 's not NOT_just NOT_another NOT_connect NOT_the NOT_dots , spy on the run picture`
- Strongest features: `run` +0.67, `'s greatest` +0.27, `'s not` +0.26, `how` +0.25, `NOT_another` +0.20
- Why: _(write the explanation here)_

### `te01168`
> proof that a thriller can be sleekly shot , expertly cast , paced with crisp professionalism and still be a letdown if its twists and turns hold no more surprise than yesterday 's weather report

- Gold **negative** · bi: positive (p+ 0.78) · bi_neg: positive (p+ 0.89)
- Marked: `proof that a thriller can be sleekly shot , expertly cast , paced with crisp professionalism and still be a letdown if its twists and turns hold no NOT_more NOT_surprise NOT_than NOT_yesterday NOT_'s NOT_weather NOT_report`
- Strongest features: `and` +0.62, `crisp` +0.47, `cast` +0.46, `with` +0.43, `still` +0.38
- Why: _(write the explanation here)_

### `te00528`
> never mind whether you buy the stuff about barris being a cia hit man

- Gold **negative** · bi: positive (p+ 0.64) · bi_neg: positive (p+ 0.69)
- Marked: `never NOT_mind NOT_whether NOT_you NOT_buy NOT_the NOT_stuff NOT_about NOT_barris NOT_being NOT_a NOT_cia NOT_hit NOT_man`
- Strongest features: `NOT_you` +0.82, `NOT_man` +0.58, `never NOT_mind` +0.32, `NOT_being NOT_a` +0.24, `NOT_stuff` +0.12
- Why: _(write the explanation here)_

### `te00722`
> there 's not much more to this adaptation of the nick hornby novel than charm effortless , pleasurable , featherweight charm

- Gold **positive** · bi: negative (p+ 0.37) · bi_neg: negative (p+ 0.14)
- Marked: `there 's not NOT_much NOT_more NOT_to NOT_this NOT_adaptation NOT_of NOT_the NOT_nick NOT_hornby NOT_novel NOT_than NOT_charm NOT_effortless , pleasurable , featherweight charm`
- Strongest features: `NOT_much` +0.74, `not NOT_much` +0.36, `there 's` +0.35, `'s not` +0.27, `NOT_to` +0.26
- Why: _(write the explanation here)_

## Accuracy by scope length (NOT_ tokens)

| Scope | n | bi | bi_neg |
| --- | --- | --- | --- |
| 0-2 | 76 | 85.5% | 90.8% |
| 3-5 | 106 | 77.4% | 80.2% |
| 6-10 | 106 | 78.3% | 82.1% |
| 11+ | 85 | 76.5% | 74.1% |

## Contrast set: negated sentences right, by adjective

| Adjective | Without 'not' it is | uni | bi | uni_neg | bi_neg |
| --- | --- | --- | --- | --- | --- |
| good | positive | 100% | 100% | 100% | 100% |
| funny | positive | 90% | 100% | 100% | 100% |
| clever | positive | 100% | 100% | 100% | 100% |
| moving | positive | 90% | 90% | 100% | 100% |
| entertaining | positive | 70% | 90% | 100% | 100% |
| bad | negative | 0% | 0% | 30% | 10% |
| boring | negative | 0% | 0% | 0% | 0% |
| dull | negative | 0% | 0% | 0% | 0% |
| predictable | negative | 0% | 0% | 10% | 10% |
| tedious | negative | 0% | 0% | 0% | 0% |
