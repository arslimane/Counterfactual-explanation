import numpy as np
class Condidate:
    def __init__(self,query_instance,rank,pr1,data,population,problem,model,direction="greater"):
        cfPrediction = np.array(model.predict(np.reshape(data,(1,np.shape(query_instance)[0],np.shape(query_instance)[1])), verbose=0)).flatten()
        flip=0
        self.query_instance=query_instance
        if(problem=="binary-classification"):
            c1=int(np.array(pr1).flatten()[0]>0.5)
            c2=int(np.array(cfPrediction).flatten()[0]>0.5)
            flip=int(c1!=c2)
        if problem == "multi-classification":
            c1 = np.argmax(np.array(pr1).flatten())
            c2 = np.argmax(np.array(cfPrediction).flatten())
            flip = int(c1 != c2)
        n=np.sqrt(np.shape(query_instance)[0]*np.shape(query_instance)[1])
        prox = (np.linalg.norm(query_instance - data)/n)
         # Enforce the target bound
        if direction == "greater":
            valid_target = np.all([a > b for a, b in zip([cfPrediction], [pr1])])
        elif direction == "less":
            valid_target = np.all([a < b for a, b in zip([cfPrediction], [pr1])])
        else:
            valid_target = False  # Invalid direction
                
        k=[np.sum(np.abs(query_instance[:,i]-data[:,i]))/np.shape(data)[0] for i in range(np.shape(data)[1])]
        sparsity=0
        for i in k:
            if(i>1e-6):
                sparsity=sparsity+1        
        validity = (np.linalg.norm(pr1 - cfPrediction))+flip  if valid_target else 0
        diversity = (np.linalg.norm(population[0].data-data)/n) if(len(population)!=0) else 3
        for i in range(len(population)):
                d =  (np.linalg.norm(population[i].data-data)/n)
                if(diversity>d):
                    diversity=d

        fitness =  np.inf if(validity ==0) else (prox/validity)
        prox= prox
        self.data=data
        self.fitness=fitness
        self.prox=prox
        self.validity=validity
        self.diversity=diversity
        self.sparcity=sparsity
        self.rank=rank
        self.prediction=cfPrediction
    def __eq__(self, other):
        if isinstance(other, Condidate):
            n=np.sqrt(np.shape(self.query_instance)[0]*np.shape(self.query_instance)[1]) 
            return (np.linalg.norm(self.data - other.data)/n)==0
        return False

    def Update_Diversity(self,population):
        diversity = 3
        n=np.sqrt(np.shape(self.query_instance)[0]*np.shape(self.query_instance)[1])
        for i in range(len(population)):
                if (population[i]!=self):
                    d =  (np.linalg.norm(population[i].data-self.data)/n)
                    if(diversity>d):
                        diversity=d
        self.diversity=diversity


    
        