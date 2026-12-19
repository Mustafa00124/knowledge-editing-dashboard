"""English reasoning steps for the main split's two-premise belief-set questions.

A joint question tests whether a pair can be retained, a conditional fixes
one premise, and a forward question uses the edited fact and a bridge. These
are separate reasoning tasks even where no OWL proof of a withdrawal exists.
"""
import re

# Key by both links, since the same first link can have several consequences.
RULES = {
    "in_genus ∘ in_family": "An animal belongs to the family of its genus.",
    "transmitted_by ∘ in_class": "If an animal spreads a disease, the disease is spread by a member of that animal's class.",
    "lives_in ∘ located_in": "An animal confined to one country lives in that country's hemisphere.",
    "made_of ∘ atomic_number": "If a material consists mainly of one element, that element supplies the atomic number in the description.",
    "based_in ∘ located_in": "A company's base is in the hemisphere of its headquarters.",
    "stands_in ∘ in_time_zone": "A landmark has the same time zone as the city it stands in.",
    "signed_in ∘ located_in": "A signing takes place in the hemisphere of its location.",
    "set_in ∘ located_in": "A story set in one country takes place in that country's hemisphere.",
    "has_face_shape ∘ has_corner_count": "A face has as many corners as the polygon that forms it.",
    "has_father ∘ has_father": "A person's paternal grandfather is the father of that person's father.",
    "born_in ∘ located_in": "A person's birthplace is in the hemisphere of the country of birth.",
    "orbits ∘ has_surface_kind": "The surface in question is the surface of the planet the moon orbits.",
    "written_in ∘ created_by": "The creator in question is the creator of the language used to write the program.",
    "invented_at ∘ located_in": "An invention was made in the country containing its site of invention.",
    "headquartered_in ∘ located_in": "A company's headquarters are in the country containing its headquarters city.",
    "assassinated_in ∘ located_in": "An assassination took place in the country containing the city where it occurred.",
    "built_in ∘ located_in": "A ship was built in the country containing its construction site.",
    "housed_in ∘ located_in": "A painting on display at a museum is on display in the museum's country.",
    "proved_at ∘ located_in": "A proof completed at a university was completed in the university's country.",
    "found_at ∘ located_in": "An object was found in the country containing its discovery site.",
    "born_in_town ∘ located_in": "A person was born in the country containing their birth town.",
    "discovered_at ∘ located_in": "A discovery took place in the country containing its discovery site.",
}

# State contestable uniqueness assumptions in the prompts as well as the proof.
SCOPES = {
    "transmitted_by": "Assume all animal vectors of this disease belong to a single class.",
    "lives_in": "Assume the kiwi's wild range lies entirely in one hemisphere.",
    "made_of": "Consider a single principal constituent element.",
    "based_in": "Take the company's sole headquarters as its base.",
    "signed_in": "Consider only the treaty's initial signing.",
    "set_in": "Assume the story takes place entirely in one hemisphere.",
    "written_in": "Assume one implementation language and one creator of that language.",
}

EXCLUSIVE = {
    "transmitted_by": "Insects and arachnids are distinct classes.",
    "made_of": "An element has exactly one atomic number.",
    "stands_in": "The city and its landmark each have one time zone.",
    "has_face_shape": "Each polygon has a single corner count.",
    "has_father": "Only one person can be the biological paternal grandfather.",
    "orbits": "The moon has one host planet, which cannot both have and lack a solid surface.",
    "written_in": "The two named creators are different people.",
}

FORWARD = {
    "has_capital": "Identifying the capital requires identifying the country first.",
    "has_currency": "The currency sought is the currency of the headquarters country.",
    "main_language": "The language sought is the main language of the country displaying the painting.",
    "same_family_as": "Two animals are in the same family if their family memberships match.",
    "has_leg_count": "The leg count depends on the class of the animal spreading the disease.",
    "in_time_zone": "Converting local time requires the offset between the two time zones.",
    "face_corner_count": "Each face of the solid is a polygon.",
    "has_summer_in": "Use the meteorological summer of the location's hemisphere.",
    "has_summer_solstice_in": "The month of the local summer solstice depends on the hemisphere.",
    "made_of_atomic_number": "Use the atomic number of the element specified by the edit.",
    "died_in_year": "Use the death year of the person identified as the paternal grandfather.",
    "orbits_planet_with_surface": "Classify the host planet by its surface.",
    "nationality": "Use the nationality of the person who created the implementation language.",
}


def premise_steps(rec, item):
    """Required steps before the answer. Conditional hypotheses are never asserted as retained facts."""
    edit = rec["edit"]
    delete = rec["edit_operation"] == "delete"
    kind = item["derivation"]
    mark = "removed fact" if delete else "edit"
    change = f'{edit["statement"]} ({mark})'
    if kind == "forward":
        bridge, = item["bridge"]
        role = re.split(" ∘ | ⊑ ", item["axiom"])[-1]
        rule = FORWARD[role]
        if role == "in_time_zone" and not delete:
            rule = "Places in the same time zone show the same local time."
        steps = [change, bridge.replace("D.C..", "D.C.") + " (stored)", rule + " (rule)"]
        if delete:
            steps.append("The required link is now unknown. The stored fact cannot establish it on its own.")
        return steps

    p1, p2 = (s.replace("D.C..", "D.C.") for s in edit["premises"])
    path = item["axiom"].split(" ⊑ ")[0]
    rel = path.split(" ∘ ")[0]
    rule = RULES[path] + " (rule)"
    first = False
    if kind == "joint":
        steps = [p1 + " (stored)", p2 + " (stored)", rule]
    elif kind == "conditional":
        given, = item["bridge"]
        if given not in edit["premises"]:
            raise ValueError("conditional must fix one of the two premises")
        first = given == edit["premises"][0]
        steps = [(p1 if first else p2) + " (given)", rule]
    else:
        raise ValueError("unknown premise question")
    if kind == "conditional" and (delete or not first):
        steps.append("Suppose we also retained the other premise that " + clause(p2 if first else p1) + ".")
    if delete or not first:
        steps.append("Keeping both premises would imply that " + clause(edit["original"]) + ".")
    steps.append(change)
    if delete:
        if kind == "conditional":
            steps.append("The other premise would restore the withdrawn fact. No replacement is given.")
        else:
            steps.append("Retaining both would restore the withdrawn fact, so at least one premise must be withdrawn.")
    else:
        if rel in SCOPES:
            steps.append(SCOPES[rel] + " (assumption)")
        steps.append(EXCLUSIVE.get(rel, "The location is in just one hemisphere, either northern or southern.") + " (rule)")
        if kind == "conditional" and not first:
            steps.append("The edit rules out the first premise and any alternative that yields the same old conclusion.")
    return steps


def clause(sentence):
    text = sentence.rstrip(".")
    return text[0].lower() + text[1:] if text.startswith(("The ", "A ", "Each ")) else text


def gaps(rec, item):
    """Check the required premise steps in order, independently of OWL proof availability."""
    try:
        expected = premise_steps(rec, item)
    except (KeyError, ValueError) as exc:
        return [f"invalid or unsupported premise route ({exc})"]
    chain = item.get("chain") or []
    missing = []
    # Require the actual rule and premise texts. Counting tags is insufficient.
    pos = 0
    for sentence in expected:
        try:
            pos = chain.index(sentence, pos) + 1
        except ValueError:
            missing.append(sentence)
    conclusion = chain[-1].casefold() if chain else ""
    if not conclusion.startswith(("so ", "so:")):
        missing.append("conclusion")
    elif item.get("new_answer") is None and "don't know" not in conclusion:
        missing.append("withdrawal leaves the answer unknown")
    elif item["derivation"] == "joint" and "no" not in conclusion.split(".")[0].split():
        missing.append("conclusion rejecting the conjunction")
    if item["derivation"] == "joint":
        if item.get("bridge") != rec["edit"]["premises"]:
            missing.append("both original premises")
        if item.get("new_answer") != "no":
            missing.append("joint rejection")
    if item["derivation"] != "joint" and rec["edit_operation"] == "delete":
        if item.get("new_answer") is not None:
            missing.append("no replacement after withdrawal")
    if rec["edit_operation"] == "replace":
        route = rec["queries"]["derived"][0]["axiom"].split(" ∘ ")[0]
        assumption = SCOPES.get(route)
        if assumption and any(assumption not in q["prompt"] for q in [item, *item.get("variants", [])]):
            missing.append("explicit assumption in every question format")
    return missing


def revision_chain(rec, item):
    """Apply the scoped prompts and reasoning steps to an ABox revision."""
    route = rec["queries"]["derived"][0]["axiom"].split(" ∘ ")[0]
    scope = SCOPES.get(route)
    if scope:
        for version in [item, *item.get("variants", [])]:
            if not version["prompt"].startswith(scope):
                version["prompt"] = scope + " " + version["prompt"]
    conclusion = item["chain"][-1]
    if item["derivation"] == "joint":
        conclusion = "So the answer is no. The two premises together contradict the edit."
    elif item["derivation"] == "conditional" and item["bridge"] == rec["edit"]["premises"][1:]:
        answer = item["new_answer"]
        conclusion = "So the answer is " + answer[0].lower() + answer[1:] + "."
    item["chain"] = premise_steps(rec, item) + [conclusion]
