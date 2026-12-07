# Error report — dev, negated sentences, bi_neg vs bi

Negated sentences: 199. Accuracy: bi 76.4%, bi_neg 78.9%.

| Group | Sentences |
| --- | --- |
| fixed_by_marking | 13 |
| broken_by_marking | 8 |
| both_wrong | 34 |

## fixed by marking

### `de00745`
> the film makes a fatal mistake it asks us to care about a young man whose only apparent virtue is that he is not quite as unpleasant as some of the people in his life

- Gold **negative** · bi: positive (p+ 0.50) · bi_neg: negative (p+ 0.31)
- Marked: `the film makes a fatal mistake it asks us to care about a young man whose only apparent virtue is that he is not NOT_quite NOT_as NOT_unpleasant NOT_as NOT_some NOT_of NOT_the NOT_people NOT_in NOT_his NOT_life`
- Strongest features: `only` +0.72, `mistake` +0.51, `fatal` +0.34, `apparent` +0.24, `NOT_as` +0.24
- Why: _(write the explanation here)_

### `de00615`
> and the lesson , in the end , is nothing new

- Gold **negative** · bi: positive (p+ 0.52) · bi_neg: negative (p+ 0.34)
- Marked: `and the lesson , in the end , is nothing NOT_new`
- Strongest features: `nothing` +1.12, `nothing NOT_new` +0.56, `NOT_new` +0.50, `lesson` +0.31, `end ,` +0.26
- Why: _(write the explanation here)_

### `de00167`
> scorsese does n't give us a character worth giving a damn about

- Gold **negative** · bi: positive (p+ 0.58) · bi_neg: negative (p+ 0.23)
- Marked: `scorsese does n't NOT_give NOT_us NOT_a NOT_character NOT_worth NOT_giving NOT_a NOT_damn NOT_about`
- Strongest features: `n't` +0.78, `does n't` +0.54, `NOT_about` +0.41, `NOT_worth` +0.31, `does` +0.22
- Why: _(write the explanation here)_

### `de00556`
> nervous breakdowns are not entertaining

- Gold **negative** · bi: positive (p+ 0.61) · bi_neg: negative (p+ 0.21)
- Marked: `nervous breakdowns are not NOT_entertaining`
- Strongest features: `not` +0.43, `are not` +0.32, `are` +0.18, `NOT_entertaining` +0.11, `nervous` -0.09
- Why: _(write the explanation here)_

### `de00477`
> a great ensemble cast ca n't lift this heartfelt enterprise out of the familiar

- Gold **negative** · bi: positive (p+ 0.59) · bi_neg: negative (p+ 0.39)
- Marked: `a great ensemble cast ca n't NOT_lift NOT_this NOT_heartfelt NOT_enterprise NOT_out NOT_of NOT_the NOT_familiar`
- Strongest features: `n't` +1.02, `NOT_out NOT_of` +0.44, `NOT_of` +0.34, `NOT_this` +0.30, `NOT_the` +0.19
- Why: _(write the explanation here)_

## broken by marking

### `de00202`
> mcconaughey 's fun to watch , the dragons are okay , not much fire in the script

- Gold **positive** · bi: positive (p+ 0.51) · bi_neg: negative (p+ 0.42)
- Marked: `mcconaughey 's fun to watch , the dragons are okay , not NOT_much NOT_fire NOT_in NOT_the NOT_script`
- Strongest features: `NOT_much` +0.69, `not NOT_much` +0.33, `NOT_fire` +0.30, `to` +0.23, `NOT_script` +0.23
- Why: _(write the explanation here)_

### `de00437`
> whether you like rap music or loathe it , you ca n't deny either the tragic loss of two young men in the prime of their talent or the power of this movie

- Gold **positive** · bi: positive (p+ 0.50) · bi_neg: negative (p+ 0.15)
- Marked: `whether you like rap music or loathe it , you ca n't NOT_deny NOT_either NOT_the NOT_tragic NOT_loss NOT_of NOT_two NOT_young NOT_men NOT_in NOT_the NOT_prime NOT_of NOT_their NOT_talent NOT_or NOT_the NOT_power NOT_of NOT_this NOT_movie`
- Strongest features: `NOT_movie` +0.60, `n't` +0.52, `like` +0.44, `or` +0.44, `NOT_or` +0.43
- Why: _(write the explanation here)_

### `de00121`
> the x potion gives the quickly named blossom , bubbles and buttercup supernatural powers that include extraordinary strength and laser beam eyes , which unfortunately do n't enable them to discern flimsy screenplays

- Gold **negative** · bi: negative (p+ 0.47) · bi_neg: positive (p+ 0.61)
- Marked: `the x potion gives the quickly named blossom , bubbles and buttercup supernatural powers that include extraordinary strength and laser beam eyes , which unfortunately do n't NOT_enable NOT_them NOT_to NOT_discern NOT_flimsy NOT_screenplays`
- Strongest features: `and` +0.70, `gives` +0.66, `eyes` +0.62, `extraordinary` +0.54, `gives the` +0.38
- Why: _(write the explanation here)_

### `de00744`
> you do n't have to know about music to appreciate the film 's easygoing blend of comedy and romance

- Gold **positive** · bi: positive (p+ 0.69) · bi_neg: negative (p+ 0.18)
- Marked: `you do n't NOT_have NOT_to NOT_know NOT_about NOT_music NOT_to NOT_appreciate NOT_the NOT_film NOT_'s NOT_easygoing NOT_blend NOT_of NOT_comedy NOT_and NOT_romance`
- Strongest features: `n't` +0.72, `NOT_to` +0.43, `NOT_know` +0.40, `NOT_about` +0.38, `do` +0.35
- Why: _(write the explanation here)_

### `de00252`
> not since tom cruise in risky business has an actor made such a strong impression in his underwear

- Gold **positive** · bi: positive (p+ 0.55) · bi_neg: negative (p+ 0.12)
- Marked: `not NOT_since NOT_tom NOT_cruise NOT_in NOT_risky NOT_business NOT_has NOT_an NOT_actor NOT_made NOT_such NOT_a NOT_strong NOT_impression NOT_in NOT_his NOT_underwear`
- Strongest features: `NOT_an` +0.59, `NOT_in NOT_his` +0.29, `not` +0.22, `NOT_impression` +0.19, `NOT_actor` +0.19
- Why: _(write the explanation here)_

## both wrong

### `de00392`
> no screen fantasy adventure in recent memory has the showmanship of clones ' last 45 minutes

- Gold **positive** · bi: negative (p+ 0.37) · bi_neg: negative (p+ 0.06)
- Marked: `no NOT_screen NOT_fantasy NOT_adventure NOT_in NOT_recent NOT_memory NOT_has NOT_the NOT_showmanship NOT_of NOT_clones NOT_' NOT_last NOT_45 NOT_minutes`
- Strongest features: `no` +1.10, `NOT_last` +0.43, `NOT_of` +0.34, `NOT_minutes` +0.30, `NOT_the` +0.19
- Why: _(write the explanation here)_

### `de00430`
> a marvel like none you 've seen

- Gold **positive** · bi: negative (p+ 0.37) · bi_neg: negative (p+ 0.48)
- Marked: `a marvel like none NOT_you NOT_'ve NOT_seen`
- Strongest features: `none` +1.06, `like` +0.93, `NOT_'ve NOT_seen` +0.13, `NOT_seen` +0.02, `NOT_'ve` -0.04
- Why: _(write the explanation here)_

### `de00665`
> whether writer director anne fontaine 's film is a ghost story , an account of a nervous breakdown , a trip down memory lane , all three or none of the above , it is as seductive as it is haunting

- Gold **positive** · bi: negative (p+ 0.44) · bi_neg: negative (p+ 0.25)
- Marked: `whether writer director anne fontaine 's film is a ghost story , an account of a nervous breakdown , a trip down memory lane , all three or none NOT_of NOT_the NOT_above , it is as seductive as it is haunting`
- Strongest features: `down` +0.50, `none` +0.46, `ghost` +0.40, `or` +0.40, `NOT_above` +0.31
- Why: _(write the explanation here)_

### `de00654`
> it 's about following your dreams , no matter what your parents think

- Gold **positive** · bi: negative (p+ 0.37) · bi_neg: negative (p+ 0.15)
- Marked: `it 's about following your dreams , no NOT_matter NOT_what NOT_your NOT_parents NOT_think`
- Strongest features: `no` +0.85, `NOT_what` +0.43, `, no` +0.31, `NOT_think` +0.20, `NOT_your` +0.17
- Why: _(write the explanation here)_

### `de00196`
> if your taste runs to ` difficult ' films you absolutely ca n't miss it

- Gold **positive** · bi: negative (p+ 0.33) · bi_neg: negative (p+ 0.27)
- Marked: `if your taste runs to ` difficult ' films you absolutely ca n't NOT_miss NOT_it`
- Strongest features: `n't` +0.77, `taste` +0.58, `difficult` +0.42, ``` +0.42, `NOT_it` +0.41
- Why: _(write the explanation here)_

## Accuracy by scope length (NOT_ tokens)

| Scope | n | bi | bi_neg |
| --- | --- | --- | --- |
| 0-2 | 28 | 60.7% | 71.4% |
| 3-5 | 52 | 75.0% | 78.8% |
| 6-10 | 73 | 86.3% | 87.7% |
| 11+ | 46 | 71.7% | 69.6% |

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
