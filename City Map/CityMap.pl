% Graph of Kathmandu Valley using Prolog

% Direct road connections between places
connected(kathmandu, chabahil).
connected(kathmandu, koteshwor).
connected(chabahil, boudha).
connected(boudha, jorpati).
connected(jorpati, gokarneshwor).
connected(koteshwor, thimi).
connected(thimi, bhaktapur).
connected(koteshwor, patan).
connected(patan, satdobato).
connected(satdobato, godawari).

% Roads are bidirectional
road(X, Y) :-
    connected(X, Y).

road(X, Y) :-
    connected(Y, X).

% Find a path between two places
path(Start, Destination, Path) :-
    travel(Start, Destination, [Start], ReversePath),
    reverse(ReversePath, Path).

% Destination reached
travel(X, Y, Visited, [Y|Visited]) :-
    road(X, Y),
    \+ member(Y, Visited).

% Search through intermediate places
travel(X, Y, Visited, Path) :-
    road(X, Z),
    \+ member(Z, Visited),
    travel(Z, Y, [Z|Visited], Path).
