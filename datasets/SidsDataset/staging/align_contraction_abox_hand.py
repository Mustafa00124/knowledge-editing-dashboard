"""Question modality variants for ABox contraction reasoning questions not
worded as their revision's (staging/align_contraction_abox.py). Belief set
records follow four templates (joint, given P which country, given P where,
think of the country) and get variants built from their wording with the
distractors below; the rest are written out. A joint question tests retention. Other contraction questions expect
"I don't know", so every variant keeps the old answer and expects none."""
import re

DIS = {  # country -> two wrong countries for a choice version (the second is the yes/no distractor's)
    'The United States': ['Canada', 'Mexico'], 'the United States': ['Canada', 'Mexico'],
    'The United Kingdom': ['Ireland', 'France'], 'the United Kingdom': ['Ireland', 'France'],
    'Japan': ['China', 'South Korea'], 'The Netherlands': ['Belgium', 'Germany'], 'Egypt': ['Sudan', 'Libya'],
    'England': ['Scotland', 'Wales'], 'Germany': ['Austria', 'Switzerland'], 'Switzerland': ['France', 'Austria'],
    'Sweden': ['Norway', 'Denmark'],
}
THIRD = {  # (what the last question asks, its old answer) -> two wrong answers
    'Washington, D.C.': ['New York City', 'Ottawa'], 'London': ['Dublin', 'Edinburgh'], 'Cairo': ['Alexandria', 'Khartoum'],
    'Berlin': ['Vienna', 'Munich'], 'Bern': ['Geneva', 'Zurich'], 'Stockholm': ['Oslo', 'Copenhagen'],
    'The US dollar': ['The Canadian dollar', 'The euro'], 'The Japanese yen': ['The Chinese yuan', 'The South Korean won'],
    'English': ['French', 'Spanish'], 'Dutch': ['German', 'French'],
}


def v(fmt, prompt, old, options=None, polarity=None):
    out = {'format': fmt, 'prompt': prompt}
    if options:
        out['options'] = options
    out['original_answer'] = old
    out['new_answer'] = None
    if polarity:
        out['polarity'] = polarity
    return out


def inline(o):
    return o[0].lower() + o[1:] if o.split()[0] in ('The', 'A', 'An') else o


def listing(opts):
    low = lambda o: o[0].lower() + o[1:] if o.split()[0] in ('The', 'A', 'An', 'Four', 'Six', 'Eight', 'Viscous', 'Runny') else o
    return ', '.join(low(o) for o in opts[:-1]) + ', or ' + low(opts[-1])


def belief_set(q, j):
    p, old = q['prompt'], q['original_answer']
    if j == 0:
        ask = 'Can both of these statements be retained as known facts? '
        if ask in p:
            # A scope sentence the paired revision opens with may come first
            # ("Assume ...", "Consider only ..."): keep it in front.
            scope, statements = p.split(ask, 1)
            options = ['Both can be retained', 'At least one must be withdrawn']
            return [{'format': 'choice', 'prompt': scope + 'Can both statements be retained as known facts, or must at least one be withdrawn? ' + statements,
                     'options': options, 'original_answer': options[0], 'new_answer': options[1]}]
        m = re.fullmatch(r'Is it true both that (.+) and that (.+)\?', p)
        a, b = m[1], m[2]
        cap = lambda s: s[0].upper() + s[1:]
        return [{'format': 'choice', 'prompt': f'Are both of these statements true, or is at least one of them false? (1) {cap(a)}. (2) {cap(b)}.',
                 'options': ['Both are true', 'At least one of them is false'], 'original_answer': 'Both are true',
                 'new_answer': 'At least one of them is false' if q.get('new_answer') == 'no' else None}]
    if j == 1:
        m = re.fullmatch(r'(Given that .+), in which country is (.+)\?', p)
        if not m:
            return None
        given, x = m[1], m[2]
        c = old[0].upper() + old[1:]
        d1, d2 = DIS[c]
        return [v('choice', f'{given}, in which country is {x}: {listing([c, d1, d2])}?', c, [c, d1, d2]),
                v('yes_no', f'{given}, is {x} in {inline(c)}?', 'yes', polarity='old'),
                v('yes_no', f'{given}, is {x} in {d1}?', 'no', polarity='new')]
    if j == 2:
        m = re.fullmatch(r'(Given that .+), (where (?:was|is) .+?): (.+), elsewhere in (.+), or outside (.+)\?', p)
        if not m:
            return None
        given, where, place, country = m[1], m[2], m[3], m[4]
        verb_q = where.replace('where was ', 'was ').replace('where is ', 'is ')
        head, _, tail = verb_q.partition(' ')
        subj_pred = tail
        return [v('yes_no', f'{given}, {head} {subj_pred} {place}?', 'yes', polarity='old'),
                v('yes_no', f'{given}, {head} {subj_pred} outside {country}?', 'no', polarity='new')]
    if j == 3:
        m = re.fullmatch(r'(Think of the country \(not the \w+\) where .+?\.) What is the (capital city|currency|main language) of that country\?', p)
        if not m:
            return None
        stem, what = m[1], m[2]
        d1, d2 = THIRD[old]
        opts = [old, d1, d2]
        return [v('choice', f'{stem} What is the {what} of that country: {listing(opts)}?', old, opts),
                v('yes_no', f'{stem} Is its {what} {inline(old)}?', 'yes', polarity='old'),
                v('yes_no', f'{stem} Is its {what} {inline(d1)}?', 'no', polarity='new')]


def both(yes_p, no_p):
    return [v('yes_no', yes_p, 'yes', polarity='old'), v('yes_no', no_p, 'no', polarity='new')]


def opened(question, options, old, yes_p, no_p):
    return [v('choice', question.rstrip('?') + ': ' + listing(options) + '?', old, options)] + both(yes_p, no_p)


HAND = {
 ('biology-delete-0001', 3): both('Does the Komodo dragon shed its skin?', 'Does the Komodo dragon feed its young on milk?'),
 ('biology-delete-0004', 0): both('Does the INS gene encode insulin?', 'Does the HBB gene encode insulin?'),
 ('chemistry-delete-0004', 0): both('Does iron have the chemical symbol Fe?', 'Does fluorine have the chemical symbol Fe?'),
 ('finance-delete-0004', 0): both('Is JPMorgan Chase the largest bank headquartered in New York City?',
                                  'Is Barclays the largest bank headquartered in New York City?'),
 ('geography-delete-0001', 1): opened('In which months does Thiruvananthapuram get its heaviest rain?',
                                      ['June to September', 'December to March', 'April to May'], 'June to September',
                                      'Does Thiruvananthapuram get its heaviest rain from June to September?',
                                      'Does Thiruvananthapuram get its heaviest rain from December to March?'),
 ('geography-delete-0001', 3): opened('What is the typical temperature pattern in Thiruvananthapuram?',
                                      ['Warm all year round', 'Cold winters and hot summers', 'Mild winters and cool summers'], 'Warm all year round',
                                      'Is Thiruvananthapuram warm all year round?', 'Does Thiruvananthapuram have cold winters and hot summers?'),
 ('geography-delete-0002', 3): opened('How viscous is the lava that Mount Hood erupts?', ['Viscous', 'Runny'], 'Viscous',
                                      'Is the lava that Mount Hood erupts viscous?', 'Is the lava that Mount Hood erupts runny?'),
 ('geography-delete-0003', 1): opened('What is the typical temperature pattern in Bergen?',
                                      ['Mild winters and cool summers', 'Cold winters and hot summers', 'Warm all year round'],
                                      'Mild winters and cool summers', 'Does Bergen have mild winters and cool summers?',
                                      'Does Bergen have cold winters and hot summers?'),
 ('geography-delete-0003', 3): both('Is temperate broadleaf forest the natural vegetation around Bergen?',
                                    'Is tropical forest the natural vegetation around Bergen?'),
 ('geography-delete-0004', 0): opened('What is the capital of Togo?', ['Lomé', 'Accra', 'Cotonou'], 'Lomé',
                                      'Is Lomé the capital of Togo?', 'Is Accra the capital of Togo?'),
 ('geography-delete-0005', 0): opened('Which time zone is the Space Needle in?', ['Pacific Time', 'Mountain Time', 'Eastern Time'],
                                      'Pacific Time', 'Is the Space Needle in Pacific Time?', 'Is the Space Needle in Mountain Time?'),
 ('geography-delete-0006', 0): both('Does Linz lie in the drainage basin of the Black Sea?', 'Does Linz lie in the drainage basin of the Baltic Sea?'),
 ('geography-delete-0006', 1): both('Does Linz lie in the drainage basin of the Mediterranean Sea?', 'Does Linz lie in the drainage basin of the North Sea?'),
 ('geography-delete-0006', 2): both('Does Linz lie in the drainage basin of the Atlantic Ocean?', 'Does Linz lie in the drainage basin of the Indian Ocean?'),
 ('geography-delete-0006', 3): both("Does Linz lie in the Danube's drainage basin?", "Does Linz lie in the Rhine's drainage basin?"),
 ('history-delete-0004', 0): [v('choice', 'Which is the largest amphitheatre in Rome: the Colosseum, the Amphitheatre of Statilius Taurus, or the Theatre of Marcellus?',
                                'The Colosseum', ['The Colosseum', 'The Amphitheatre of Statilius Taurus', 'The Theatre of Marcellus'])],
 ('history-delete-0004', 1): opened('On which continent is the Colosseum?', ['Europe', 'Asia', 'Africa'], 'Europe',
                                    'Is the Colosseum in Europe?', 'Is the Colosseum in Asia?'),
 ('history-delete-0004', 2): both('Is the Colosseum in the Eastern Hemisphere?', 'Is the Colosseum in the Western Hemisphere?'),
 ('history-delete-0004', 3): both('Is the Colosseum in the Northern Hemisphere?', 'Is the Colosseum in the Southern Hemisphere?'),
 ('literature-delete-0004', 0): both('Is exactly one of The Birth of Venus, Las Meninas and The Night Watch displayed at the Uffizi?',
                                     'Is it true that the Uffizi displays none of The Birth of Venus, Las Meninas and The Night Watch?'),
 ('mathematics-delete-0004', 0): both('Is Liber Abaci the most famous work of Fibonacci?', 'Is the Almagest the most famous work of Fibonacci?'),
 ('people-delete-0004', 0): opened('Who was the husband of Elizabeth II?', ['Prince Philip', 'Prince Albert', 'Prince Charles'], 'Prince Philip',
                                   'Was Prince Philip the husband of Elizabeth II?', 'Was Prince Albert the husband of Elizabeth II?'),
 ('physics-delete-0002', 2): both('Is the surface of Aldebaran cooler than the surface of the Sun?', 'Is the surface of Aldebaran hotter than the surface of the Sun?'),
 ('physics-delete-0002', 3): both('Does Aldebaran appear red or orange?', 'Does Aldebaran appear white?'),
 ('physics-delete-0004', 0): both('Is Sirius the brightest star in Canis Major?', 'Is Adhara the brightest star in Canis Major?'),
 ('physics-delete-0004', 3): [v('choice', 'Which of these stars is in the same constellation as Adhara: Sirius, Polaris, or Vega?', 'Sirius',
                                ['Sirius', 'Polaris', 'Vega'])],
 ('technology-delete-0004', 0): both('Is the PlayStation 2 the best-selling console made by Sony?', 'Is the PlayStation 4 the best-selling console made by Sony?'),
}
HAND.update({
 ('biology-delete-0007', 1): both('Given that the house cat belongs to the genus Felis, is the genus Felis in the cat family (Felidae)?',
                                  'Given that the house cat belongs to the genus Felis, is the genus Felis in the dog family (Canidae)?'),
 ('biology-delete-0007', 2): both('Given that the genus Felis is in the cat family (Felidae), does the house cat belong to the genus Felis?',
                                  'Given that the genus Felis is in the cat family (Felidae), does the house cat belong outside the cat family?'),
 ('biology-delete-0007', 3): both('Is the lion in the same family as the house cat?', 'Is the grey wolf in the same family as the house cat?'),
 ('biology-delete-0008', 1): both('Given that malaria is spread by Anopheles mosquitoes, are Anopheles mosquitoes insects?',
                                  'Given that malaria is spread by Anopheles mosquitoes, are Anopheles mosquitoes arachnids?'),
 ('biology-delete-0008', 2): both('Given that Anopheles mosquitoes are insects, is malaria spread by Anopheles mosquitoes?',
                                  'Given that Anopheles mosquitoes are insects, is malaria spread by an animal that is not an insect?'),
 ('biology-delete-0008', 3): opened('How many legs does the kind of animal that spreads malaria have?', ['Four', 'Six', 'Eight'], 'Six',
                                    'Does the kind of animal that spreads malaria have six legs?',
                                    'Does the kind of animal that spreads malaria have eight legs?'),
 ('history-delete-0006', 3): both('Is the island Napoleon was exiled to after Waterloo usually counted as part of Africa?',
                                  'Is the island Napoleon was exiled to after Waterloo usually counted as part of Oceania?'),
})
BELIEF_SET = ('-0007', '-0008')
