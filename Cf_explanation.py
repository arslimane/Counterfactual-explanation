import numpy as np
from tqdm import tqdm
import pandas as pd
import random
import matplotlib.pyplot as plt
import topsispy as tp
from mpl_toolkits.mplot3d import Axes3D
from IPython.display import clear_output
from deap import base, creator, tools, algorithms
from sklearn.metrics import pairwise_distances
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_classification
from functools import cmp_to_key
from matplotlib.colors import Normalize
import matplotlib.cm as cm
class Condidate:
    def __init__(self,query_instance,pr1,data,population,problem,model,direction="greater"):
        pr2 = np.array(model.predict(np.reshape(data,(1,np.shape(data)[0],np.shape(data)[1])), verbose=0)).flatten()
        flip=0
        if(problem=="binary-classification"):
            c1=int(np.array(pr1).flatten()[0]>0.5)
            c2=int(np.array(pr2).flatten()[0]>0.5)
            flip=int(c1!=c2)
        if problem == "multi-classification":
            c1 = np.argmax(np.array(pr1).flatten())
            c2 = np.argmax(np.array(pr2).flatten())
            flip = int(c1 != c2)
        n=np.sqrt(np.shape(data)[0]*np.shape(data)[1])
        prox = (np.linalg.norm(query_instance - data)/n)
         # Enforce the target bound
        if direction == "greater":
            valid_target = np.all([a > b for a, b in zip([pr2], [pr1])])
        elif direction == "less":
            valid_target = np.all([a < b for a, b in zip([pr2], [pr1])])
        else:
            valid_target = False  # Invalid direction
                
        k=[np.sum(np.abs(query_instance[:,i]-data[:,i]))/np.shape(data)[0] for i in range(np.shape(data)[1])]
        sparcity=0
        for i in k:
            if(i>1e-6):
                sparcity=sparcity+1        
        validity = (np.linalg.norm(pr1 - pr2))+flip  if valid_target else 0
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
        self.sparcity=sparcity
        self.rank=np.inf
        
        


class Conterfactual:
    def __init__(self,model,query_instance,problem,total_CFs,number_of_features,length,direction="greater",permitted_features=[],correlated_feature=[]):
        self.model = model
        self.query_instance=query_instance
        self.prediction_QI=np.array(self.model.predict(np.reshape(query_instance,(1,np.shape(query_instance)[0],np.shape(query_instance)[1])), verbose=0)).flatten()[0]
        self.problem=problem
        self.total_CFs=total_CFs
        self.number_of_features=number_of_features
        self.length=length
        self.correlated_feature=correlated_feature
        self.permitted_features=permitted_features if(permitted_features) else range(self.number_of_features)
        self.list_Cf=[]
        self.direction=direction
    def selection(self, data:list[Condidate], sign, weights):
            f=[]
            pro=[]
            validity=[]
            diversity=[]
            sparcity=[]
            for i in tqdm(range(len(data)), desc="selection..."):
                pro.append(data[i].prox)
                validity.append(data[i].validity)
                diversity.append(data[i].diversity)
                sparcity.append(data[i].sparcity)
                f.append(data[i].fitness)
            matrix=np.transpose([validity,pro,diversity,sparcity])   #validity(maximize),proximity(minimize),diversity(maximize),sparcity(maximize)
            rank=tp.topsis(matrix, weights, sign)
            df=pd.DataFrame({"data":data,"f":rank[1]})
            df=df.sort_values(by=['f'],ascending=False,ignore_index=True)
            t=df.head(n=self.total_CFs)
            t=t['data']
            return t

    

    def generate(self,data2:list[Condidate],prob=0.8):
        new_generation = []
        if(random.random()<prob):
            for l in tqdm(range(self.total_CFs), desc="generating..."):
                pi1 = random.randint(0, len(data2) - 1)
                pi2 = random.randint(0, len(data2) - 1)
                p1 = np.copy(data2[pi1].data)
                p2 = np.copy(data2[pi2].data)
                # Generate a random feature number 
                b=random.randint(0,self.length-1)
                e=random.randint(b,min(b+int(0.2*self.length),self.length-1))
                rnd_f=random.choice([i for i in range(self.number_of_features) if i in self.permitted_features])
                for j in range(b,e):
                        k = p1[j][rnd_f]
                        p1[j][rnd_f] = p2[j][rnd_f]
                        p2[j][rnd_f] = k
                if(self.correlated_feature):
                    for group in self.correlated_feature:
                        if rnd_f in group:
                            for correlated_feat in group:
                                if correlated_feat != rnd_f:
                                    for j in range(b,e):  
                                        k = p1[j][correlated_feat]
                                        p1[j][correlated_feat] = p2[j][correlated_feat]
                                        p2[j][correlated_feat] = k                      
                new_generation.append(Condidate(query_instance=self.query_instance,pr1=self.prediction_QI,data=p1,direction=self.direction,population=data2,problem=self.problem,model=self.model))
                new_generation.append(Condidate(query_instance=self.query_instance,pr1=self.prediction_QI,data=p2,direction=self.direction,population=data2,problem=self.problem,model=self.model))
        return new_generation
    def mutation(self, data2:list[Condidate], prob=0.2):
        muta = []
        if random.random() < prob:
            for _ in tqdm(range(5), desc="mutation..."):
                individual = np.copy(data2[random.randint(0, len(data2) - 1)].data)
                feature = random.choice([i for i in range(self.number_of_features) if i in self.permitted_features])
                mutation_amount = random.uniform(-0.2, 0.2)
                # Ensure the mutation remains within valid bounds
                individual[:, feature] = np.clip(individual[:, feature] + mutation_amount, 0, 1)
                muta.append(Condidate(query_instance=self.query_instance,pr1=self.prediction_QI,data=individual,direction=self.direction,population=data2,problem=self.problem,model=self.model))
        return muta
    
    def evaluate(self,data:list[Condidate]):
        m=np.inf
        index=0
        for i in tqdm(range(len(data)), desc="evaluating..."):
            f=data[i].fitness
            if(f<m):
                m=f
                index=i
        return m,index
    
    def is_convergent(self,array, tolerance=1e-6):
        a=0
        for i in range(1, len(array)):
            if (abs(array[i] - array[i-1]) > tolerance or array[i]>0.5):
                a=0
            else:
                a=a+1
        if(a>=50):
            return True
        else :
            return False 
    def filtering(self,data:list[Condidate]):
        dt=[]
        for i in tqdm(range(len(data)), desc="filtering..."):
           if(data[i].fitness!=np.inf):
               dt.append(data[i])
        return dt   
       


    def GENO_TOPSIS(self, population, weights=[0.5, 0.5, 0.1,0.5],max_itera=5000):
        r=population
        loss=[1,2,3]
        iteration=0
        metric=0
        best_population=[]
        sign = [1, -1, 1,-1]
        try:
            while(not(self.is_convergent(loss)) and iteration< max_itera):
                f=self.selection(r,sign,weights)
                r=self.generate(f)
                if(len(r)!=0):
                    r=np.concatenate((f, r), axis=0)
                else:r=f
                m=self.mutation(r)
                if(len(m)!=0):
                    r=np.concatenate((r, m), axis=0)
                r1=self.filtering(r)
                metric,_=self.evaluate(r)
                if(len(r1)!=0):
                    r=r1
                    best_population=best_population+r1   
                loss.append(metric)
                iteration+=1
                clear_output(wait=True)

            return r,loss[4:]
        except KeyboardInterrupt:
            print("Function was stopped manually.")
        finally:
            r=self.filtering(r)
            return r,loss[4:]
        
    def Explane(self, population, weights=[0.5, 0.5, 0.1,0.5],method="GENO-TOPSIS",max_itera=5000):
        if(self.permitted_features):
                    for i in range(len(population)):
                        for j  in range(self.number_of_features):
                            if(j not in self.permitted_features):
                                population[i][:,j]=self.query_instance[:,j]
        p=[]
        pr1=np.array(self.model.predict(np.reshape(self.query_instance,(1,self.length,self.number_of_features)), verbose=0)).flatten()[0]
        for i in range(len(population)):
            c=Condidate(query_instance=self.query_instance,pr1=pr1,data=population[i],direction=self.direction,population=p,problem=self.problem,model=self.model)
            p.append(c)
        if method == "GENO-TOPSIS":
            return self.GENO_TOPSIS(p, weights,max_itera)
        else:
            if(method == "NSGA2"):
                return self.NSGA2(population=p,max_itera=max_itera)
        # Extend for other methods if needed
        return []
    def Distribution(self, data: list[Condidate]):
        proximity_values = []
        validity_values = []
        diversity_values = []
        sparsity_values = []

        for i in tqdm(range(len(data)), desc="analysing..."):
            proximity_values.append(data[i].prox)
            validity_values.append(data[i].validity)
            diversity_values.append(data[i].diversity)
            sparsity_values.append(data[i].sparcity)
      
        unique_sparsity_values = np.unique(sparsity_values)
        num_unique_sparsity = len(unique_sparsity_values)
        colormap = cm.viridis  # Or any other colormap
        color_map = colormap(np.linspace(0, 1, num_unique_sparsity))

        # Create a dictionary to map each unique sparsity value to a color
        sparsity_to_color = {sparsity_value: color_map[i] for i, sparsity_value in enumerate(unique_sparsity_values)}

        # Get colors for each point based on sparsity
        colors = [sparsity_to_color[value] for value in sparsity_values]

        fig = plt.figure()
        ax: Axes3D = fig.add_subplot(111, projection='3d')

        # Plot the points with colors corresponding to sparsity
        scatter = ax.scatter(
            proximity_values, 
            validity_values, 
            diversity_values, 
            c=colors, 
            s=30
        )

        # Annotate each point
        for i in range(len(proximity_values)):
            ax.text(
                proximity_values[i], 
                validity_values[i], 
                diversity_values[i], 
                '%d' % i, 
                color='black', 
                fontsize=8
            )

        # Add a color bar to represent sparsity values (as discrete categories)
        colorbar = fig.colorbar(scatter, ax=ax, shrink=0.5, aspect=40, orientation='horizontal', fraction=0.02, pad=0.1)
        colorbar.set_ticks(np.linspace(0, 1, num_unique_sparsity))  # Adjust tick positions for discrete values
        colorbar.set_ticklabels([str(value) for value in unique_sparsity_values])  # Display the actual sparsity values
        colorbar.set_label('Sparsity Values')

        # Set labels for axes
        ax.set_xlabel('Proximity')
        ax.set_ylabel('Validity')
        ax.set_zlabel('Diversity')
        fig.set_facecolor('white')
        ax.set_title('Proximity vs Validity vs Diversity (Color: Sparsity)')
        plt.show()


     
    def plot_counterfactual(self,counterfactual, feature_names,top_n):
        time_steps = range(self.query_instance.shape[0])  # Assuming time_steps correspond to rows
       
        
        for i in range(top_n):  # Iterate through each feature
            plt.figure(figsize=(15, 6), dpi=200)
            plt.plot(self.query_instance.shape[1], 1, i + 1)
            plt.plot(time_steps, self.query_instance[:, i], label='Original', color='blue', alpha=0.5)
            plt.plot(time_steps, counterfactual[:, i], label='Counterfactual', color='red', linestyle='--')
            plt.title(f'Feature: {feature_names[i]}')
            plt.xlabel('Time Step')
            plt.ylabel('Value')
            plt.ylim((0,1))
            plt.legend()
            plt.tight_layout()
            plt.show()   
        
        
    
    def Visualization_series(self,counterfactual,feature_names,top_n=[]):
        if(not top_n ):
            top_n=self.number_of_features
        self.plot_counterfactual(counterfactual, feature_names,top_n)
        original_series=self.query_instance
        counterfactual_series=counterfactual
        # Assuming original_series and counterfactual_series are of shape (100, 3)
        abs_per_feature = [np.sum(np.abs(original_series[:, i]-counterfactual_series[:, i]))/self.length for i in range(top_n)]
        ax=plt.figure(figsize=(10, 5))
        plt.bar(feature_names[0:top_n], abs_per_feature, color='skyblue')
        plt.xlabel('Features') 
        plt.ylabel('MAE')
        plt.grid(color='#2A3459')
        plt.title('MAE per Feature Comparison')
        ax.set_facecolor('white')
        plt.show()
 
    
    def dominates(self,d1:Condidate, d2:Condidate):
        fitness1=(d1.prox,(-1)*d1.validity,(-1)*d1.diversity,d1.sparcity)
        fitness2=(d2.prox,(-1)*d2.validity,(-1)*d2.diversity,d1.sparcity)
        return all(f1 <= f2 for f1, f2 in zip(fitness1, fitness2)) and any(f1 < f2 for f1, f2 in zip(fitness1, fitness2))
   
    def sortNondominated(self,individuals:list[Condidate]):
        pareto_fronts = []
        n=len(individuals)
        dom_count = {i: 0 for i in range(n)}
        dominated_set = {i: [] for i in range(n)}
        fronts = []
        # Step 1: Dominance comparison
        for i in range(n):
            for j in range(n):
                if i != j:
                    if self.dominates(individuals[i], individuals[j]):
                        dominated_set[i].append(j)
                    elif self.dominates(individuals[j], individuals[i]):
                        dom_count[i] += 1
        
        # Step 2: Building fronts
        current_front = []
        for i in range(n):
            if dom_count[i] == 0:
                individuals[i].rank = 0
                current_front.append(i)
                
        pareto_fronts.append(current_front[:])
        front_idx = 0
        
        while len(pareto_fronts[front_idx]) > 0:
            next_front = []
            for i in pareto_fronts[front_idx]:
                for j in dominated_set[i]:
                    dom_count[j] -= 1
                    if dom_count[j] == 0:
                        individuals[j].rank = front_idx + 1
                        next_front.append(j)
            front_idx += 1
            pareto_fronts.append(next_front[:])
    
        # Step 3: Sorting within fronts (using crowding distance as secondary criterion if needed)
        for front in pareto_fronts[:-1]:
            front.sort(key=lambda x: individuals[x].fitness)  # Sort by fitness values
        
        
            
        return pareto_fronts[:-1]  # Exclude the last empty front
    



    def inverse_transform(self,cf,input_columns,categorical_columns,encoder,norm):
        ncf=norm.inverse_transform(cf)
        data=[]
        for i in range(len(input_columns)):
            if(categorical_columns.count(input_columns[i])!=0):
                data.append(encoder[categorical_columns.index(input_columns[i])].classes_[min(round(ncf[0][i]),len(encoder[categorical_columns.index(input_columns[i])].classes_))-1])
            else:
                data.append(round(ncf[0][i]))
        return pd.DataFrame({input_columns[i]:[data[i]] for i in range(len(input_columns))})


   
    def Visualization(self,Cfs:list[Condidate],input_columns,categorical_columns,encoder,norm):
        qi_t=self.inverse_transform(self.query_instance, input_columns, categorical_columns, encoder, norm)
        p = pd.DataFrame(columns=qi_t.index if isinstance(qi_t, pd.Series) else qi_t.columns)
        c=np.array(self.model.predict(np.reshape(self.query_instance,(1,np.shape(self.query_instance)[0],np.shape(self.query_instance)[1])), verbose=0)).flatten()[0]

        # Convert `qi_t` to DataFrame if it’s a Series, to align with `pd.concat`
        p = pd.concat([p,qi_t], ignore_index=True)
        p["Output"]=c
        

        # Loop through each counterfactual and add transformed data with "-" where values are identical to `qi_t`
        for Cf in Cfs:
            cf_t = self.inverse_transform(Cf.data, input_columns, categorical_columns, encoder, norm)
            c=np.array(self.model.predict(np.reshape(Cf.data,(1,np.shape(Cf.data)[0],np.shape(Cf.data)[1])), verbose=0)).flatten()
            # Compare and replace identical values with "-"
            cf_t_diff = cf_t.where(qi_t != cf_t, "-")
            cf_t_diff["Output"]=c
            # Concatenate each counterfactual result
            p = pd.concat([p,cf_t_diff ], ignore_index=True)

        # Resetting index for cleaner output (optional)
        p = p.drop_duplicates(subset=input_columns).reset_index(drop=True)

        
        return p
          

    def customSelectNSGA2(self,individuals:list[Condidate], k):    
        pareto_fronts =self.sortNondominated(individuals)
        selected = []
        current_rank = 0
        while len(selected) < k:
            if current_rank < len(pareto_fronts):
                front = pareto_fronts[current_rank]
                if len(selected) + len(front) <= k:
                    selected.extend(front)
                else:
                    # Sort by crowding distance within the front
                    sorted_front = sorted(front, key=lambda x: individuals[x].fitness)
                    remaining = k - len(selected)
                    selected.extend(sorted_front[:remaining])
            else:
                break
            current_rank += 1
        p=[]
        for i in selected:
            p.append(individuals[i])
        return p
    def NSGA2(self,population,max_itera,weights=[0.5,0.5,0.1,0.5]):
        r=population
        loss=[1,2,3]
        iteration=0
        metric=0
        best_population=[]
        try:
            while(not(self.is_convergent(loss)) and iteration<max_itera):
                    f=self.customSelectNSGA2(r,self.total_CFs)
                    r=self.generate(f)
                    if(len(r)!=0):
                        r=np.concatenate((f, r), axis=0)
                    else:r=f
                    m=self.mutation(r)
                    if(len(m)!=0):
                        r=np.concatenate((r, m), axis=0)
                    r1=self.filtering(r)
                    metric,_=self.evaluate(r)
                    if(len(r1)!=0):
                        r=r1
                        best_population=best_population+r1   
                    loss.append(metric)
                    iteration+=1
                    clear_output(wait=True)

            return r,loss[4:]
        except KeyboardInterrupt:
            print("Function was stopped manually.")
        finally:
            r=self.filtering(r)
            return r,loss[4:]