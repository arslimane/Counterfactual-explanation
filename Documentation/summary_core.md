---
this is a summary about what this module do 
I tried to put everything that is related to counterfctual 

---
# Counterfactual file
- Contains a representation of the counterfactual from data to data properties and how fitness function is computed we added a score_shape property to asses if the shape is respected or not. 
- Contains also teh def of the counterfactual set where we say when two counterfactual are equal and this set has only valid cfs.
# Problem file
- this is where we defined what are the problem that we are solving and how validity is computed for each case.
# metrics file
- Metric class contains static function fro each property for easy access.
- CFEvaluator class that is used to compare generation method where evaluation metrics are computed for the final set.(distance,implausibility,actionability,instability)
- The equation are clear, and we will use them in the definition after.