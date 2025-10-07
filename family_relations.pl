Here's an expanded Prolog program including **siblings** and **grandparents** predicates based on the existing family structure:

```prolog
% Facts: male(Name).
male(john).
male(michael).
male(david).

% Facts: female(Name).
female(susan).
female(linda).
female(anna).

% Facts: parent(Parent, Child).
parent(john, michael).
parent(susan, michael).
parent(john, linda).
parent(susan, linda).
parent(michael, david).
parent(anna, david).

% mother(Mother, Child).
mother(Mother, Child) :-
    female(Mother),
    parent(Mother, Child).

% father(Father, Child).
father(Father, Child) :-
    male(Father),
    parent(Father, Child).

% siblings(X, Y) - X and Y share at least one common parent and are not the same person
siblings(X, Y) :-
    parent(P, X),
    parent(P, Y),
    X \= Y.

% grandparents(Grandparent, Grandchild)
grandparents(Grandparent, Grandchild) :-
    parent(Grandparent, Parent),
    parent(Parent, Grandchild).
```

---

### Example Queries:

```prolog
% Find siblings of michael
?- siblings(michael, Sibling).

% Find all siblings pairs
?- siblings(X, Y).

% Find grandparents of david
?- grandparents(Grandparent, david).

% Find all grandchildren of john
?- grandparents(john, Grandchild).
```

---

If you'd like, I can also help define other relations such as cousins, uncles/aunts, etc. Just ask!
