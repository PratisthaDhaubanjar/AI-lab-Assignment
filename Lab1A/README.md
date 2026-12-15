# Lab 1A – Prolog Knowledge Bases

##KB1
KB1 contains basic facts about college students, their roles, hobbies, and college activities. These facts represent information that is already known to be true. For example, student(anita). represents Anita as a student, and playsGuitar(bikash). represents that Bikash plays guitar. Prolog stores these facts in its knowledge base and uses them to answer queries. Each fact ends with a full stop (.).

##KB2
KB2 contains both facts and rules. Facts represent information that is already true, whereas rules describe something that is true under certain conditions. The :- symbol means "if" in Prolog. For example, since Chitra is happy, Prolog can conclude that she listens to music. From this fact, it can also conclude that Chitra plays guitar. Similarly, Anita plays guitar because she listens to music. This shows how Prolog uses facts and rules to make conclusions.

##KB3
KB3 explains conjunction and disjunction in Prolog. A comma (,) represents AND, which means all conditions must be true. A semicolon (;) represents OR, which means at least one condition must be true. For example, a student may play guitar if they are both happy and listen to music, or if they satisfy either one of the given conditions. These operators help us write rules based on different conditions.

##KB4
KB4 introduces variables and unification in Prolog. Variables always begin with a capital letter, such as X and Y. They are used when we do not know the exact value. For example, female(X) can be used to find all individuals who are female. Prolog matches the variable with the available facts and returns the matching values. This process is called unification.

##KB5
KB5 uses facts and a general rule with variables X, Y, and Z. The rule jealous(X,Y) :- admires(X,Z), admires(Y,Z). means that X is jealous of Y if both admire the same person Z. The comma means that both conditions must be true. This rule allows Prolog to find jealousy relationships between different individuals without writing a separate rule for each person.
