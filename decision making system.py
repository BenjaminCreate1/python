Sure! I'll organize and write each expert system fully and properly in Prolog, ready to run. Each will have:

* Clear knowledge base
* Query interaction predicates
* Comments for usage

---

# 1. Medical Diagnosis Expert System

```prolog
% Medical Knowledge Base
disease(cold, [sneezing, runny_nose, sore_throat, mild_fever]).
disease(flu, [fever, chills, sweating, headache, nausea]).
disease(malaria, [fever, chills, sweating, headache, nausea]).
disease(typhoid, [fever, abdominal_pain, headache, weakness, constipation]).
disease(covid19, [fever, cough, breathing_problems, loss_of_taste, loss_of_smell]).

% Checks if user has all symptoms for Disease
has_disease(Disease) :-
    disease(Disease, Symptoms),
    check_symptoms(Symptoms).

check_symptoms([]).
check_symptoms([Symptom|Rest]) :-
    format('Do you have ~w? (yes/no): ', [Symptom]),
    read(Response),
    ( Response == yes -> check_symptoms(Rest)
    ; Response == no -> fail
    ; write('Please answer yes or no.'), nl,
      check_symptoms([Symptom|Rest])
    ).

diagnose_medical :-
    write('--- Medical Diagnosis ---'), nl,
    write('Answer the following questions with yes or no!'), nl, nl,
    ( has_disease(Disease) ->
        format('You may be suffering from: ~w~n', [Disease])
    ; write('Sorry, no matching disease found in knowledge base!'), nl
    ).
```

**Usage example:**

```prolog
?- diagnose_medical.
```

---

# 2. Animal Identification Expert System

```prolog
% Animal Knowledge Base
animal(lion, [carnivore, four_legs, mane, wild]).
animal(elephant, [herbivore, four_legs, trunk, wild]).
animal(dog, [carnivore, four_legs, domestic, barks]).
animal(parrot, [herbivore, two_legs, domestic, can_fly]).

is_animal(Animal) :-
    animal(Animal, Features),
    check_features(Features).

check_features([]).
check_features([Feature|Rest]) :-
    format('Does the animal have ~w? (yes/no): ', [Feature]),
    read(Response),
    ( Response == yes -> check_features(Rest)
    ; Response == no -> fail
    ; write('Please answer yes or no.'), nl,
      check_features([Feature|Rest])
    ).

identify_animal :-
    write('--- Identify Animal ---'), nl,
    write('Answer "yes" or "no" to the following questions.'), nl,
    ( is_animal(Animal) ->
        format('The animal is likely: ~w~n', [Animal])
    ; write('Sorry, no match found.'), nl
    ).
```

**Usage example:**

```prolog
?- identify_animal.
```

---

# 3. Car Diagnosis Expert System

```prolog
% Car Knowledge Base
car_issue(dead_battery, [slow_start, lights_off, battery_old]).
car_issue(flat_tire, [fear_short_startled, air_hissing_sound]).
car_issue(brake_problem, [squeaking_sound, brakes_soft, car_stops_slow]).

has_car_issue(Issue) :-
    car_issue(Issue, Symptoms),
    check_car_symptoms(Symptoms).

check_car_symptoms([]).
check_car_symptoms([Symptom|Rest]) :-
    format('Does car symptom: ~w apply? (yes/no): ', [Symptom]),
    read(Response),
    ( Response == yes -> check_car_symptoms(Rest)
    ; Response == no -> fail
    ; write('Please answer yes or no.'), nl,
      check_car_symptoms([Symptom|Rest])
    ).

diagnose_car :-
    write('--- Car Problem Diagnosis ---'), nl,
    write('Answer with yes/no to the following questions!'), nl,
    ( has_car_issue(Issue) ->
        format('Possible car issue: ~w~n', [Issue])
    ; write('Sorry, no car issue found.'), nl
    ).
```

**Usage example:**

```prolog
?- diagnose_car.
```

---

# 4. Decision Making System (Transport)

```prolog
:- dynamic known/2.

start_decision_making_system :-
    retractall(known(_, _)), % clear previous answers
    write('--- Welcome to Decision Making System ---'), nl,
    write('I will help you decide which transport you should use!'), nl, nl,
    decision_rules.

ask(Attribute, Value) :-
    known(Attribute, Value), !.

ask(Attribute, Value) :-
    \+ known(Attribute, _),
    question(Attribute, Value),
    assertz(known(Attribute, Value)).

question(weather, Value) :-
    write('What is the weather? (rainy/clear): '),
    read(UserInput),
    (member(UserInput, [rainy, clear]) -> Value = UserInput
    ; write('Invalid input, try again.'), nl,
      question(weather, Value)
    ).

question(distance, Value) :-
    write('What is the distance? (near/medium/far): '),
    read(UserInput),
    (member(UserInput, [near, medium, far]) -> Value = UserInput
    ; write('Invalid input, try again.'), nl,
      question(distance, Value)
    ).

question(urgency, Value) :-
    write('What is the urgency? (low/medium/high): '),
    read(UserInput),
    (member(UserInput, [low, medium, high]) -> Value = UserInput
    ; write('Invalid input, try again.'), nl,
      question(urgency, Value)
    ).

decision(car) :-
    ask(weather, rainy),
    ask(distance, far),
    ask(urgency, high).

decision(bike) :-
    ask(weather, clear),
    ask(distance, medium),
    ask(urgency, medium).

decision(walk) :-
    ask(weather, clear),
    ask(distance, near),
    ask(urgency, low).

decision(bus) :-
    ask(distance, far),
    ask(urgency, medium).

decision_rules :-
    write('Please answer a few questions:'), nl, nl,
    ( decision(Choice) ->
        format('Decision: Use a ~w!~n', [Choice])
    ; write('Could not make a clear decision based on inputs.'), nl
    ).
```

**Usage example:**

```prolog
?- start_decision_making_system.
```

---

# 5. Main Menu (Optional)

To combine all systems under one interactive menu:

```prolog
#save with pl

start :-
    write('--- Expert Menu ---'), nl,
    write('1. Medical Diagnosis'), nl,
    write('2. Identify Animal'), nl,
    write('3. Car Diagnosis'), nl,
    write('4. Decision Making (Transport)'), nl,
    write('Enter choice number: '),
    read(Choice),
    menu_choice(Choice).

menu_choice(1) :- diagnose_medical, nl, start.
menu_choice(2) :- identify_animal, nl, start.
menu_choice(3) :- diagnose_car, nl, start.
menu_choice(4) :- start_decision_making_system, nl, start.
menu_choice(_) :-
    write('Invalid choice. Try again.'), nl,
    start.
```

---

# How to Run

1. Load the Prolog file in your Prolog interpreter (`swipl`, `gprolog`, etc.).
2. Run the menu with:

```prolog
?- start.
```

or directly run any system by calling its predicate, e.g.

```prolog
?- diagnose_medical.
```

---

If you want me to generate a single file or package or add explanations for each, just say!
