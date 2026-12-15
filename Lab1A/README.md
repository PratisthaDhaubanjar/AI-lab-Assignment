##KB1 
KB1 consists of a collection of facts that represent information that is unconditionally true. Each fact describes a student, gender, activity, or event. Prolog stores these facts and uses them to answer queries. Facts are written using lowercase letters and end with a full stop.

##KB2
KB2 contains two facts and three rules. Facts represent unconditional information, whereas rules represent conditional information. The symbol :- means "if". Prolog uses Modus Ponens to derive new facts from existing facts and rules. for example, since Chitra is happy, prolog can infer that she listens to music and consequently plays guitar.

##KB3
KB3 demonstrates conjunction and disjunction in Prolog. A comma (,) represents AND, meaning both conditions must be true. A semicolon (;) represents OR, meaning at least one condition must be true. Multiple rules with the same head can also represent disjunction. In this scenario, Bikash must satisfy both conditions, whereas Chitra needs to satisfy only one condition to play guitar.

##KB4
KB4 introduces variables and unification in Prolog. Variables begin with uppercase letters and represent unknown values. For example, female(X) allows Prolog to find all individuals who are female. Unification is the process of matching variables with values in the knowledge base. Prolog can provide multiple solutions by binding the variable to different matching individuals.

##KB5
KB5 contains four facts and one general rule. The rule defines jealousy using three variables: X, Y, and Z. It states that X is jealous of Y if both admire the same person Z. The comma represents conjunction (AND), meaning both conditions must be satisfied. This demonstrates how Prolog uses variables and logical rules to identify relationships between different individuals.
