
import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model
from tensorflow.keras.losses import MAE
import matplotlib.pyplot as plt
from datetime import timedelta
from owlready2 import *

import numpy as np
from scipy.signal import savgol_filter
import tensorflow as tf
import Methods.Cf_data
import importlib
importlib.reload(Methods.Cf_data)
from Methods.Cf_data import Condidate
from mpl_toolkits.axes_grid1.inset_locator import inset_axes,mark_inset
from matplotlib import cm
from mpl_toolkits.mplot3d import Axes3D
from tqdm import tqdm
import matplotlib.colors as mcolors
import uuid

    


class CfGenerating():
    
    def __init__(self,query_Instance,timeForQueryInstance,model,min_max,Total_cf,features_name,problem,direction="DM",ValidityThresholdValue=0.02,SparsityThresholdValue=3,ProximityThresholdValue=0.05,DiversityThresholdValue=0.005):
        self.query_Instance=query_Instance
        self.model=model
        self.outputForQueryInstance=model.predict(np.reshape(query_Instance,(1,np.shape(query_Instance)[0],np.shape(query_Instance)[1])),verbose=0)[0]
        self.Total_cf=Total_cf
        self.features_name=features_name
        self.problem=problem
        self.direction=direction
        self.min_max=min_max
        self.ValidityThresholdValue=ValidityThresholdValue
        self.SparsityThresholdValue=SparsityThresholdValue
        self.ProximityThresholdValue=ProximityThresholdValue
        self.DiversityThresholdValue=DiversityThresholdValue
        self.timeForQueryInstance=timeForQueryInstance




   #-----------------------------------------------------------------------------------------------------------------------------------------------------------
   #------------------------------------------------Generation Part--------------------------------------------------------------------------------------------
   #-----------------------------------------------------------------------------------------------------------------------------------------------------------
    def Generate_Candidates(self, max_iterations=1000,selected_cf=[]):
        """
        Generate counterfactual candidates by perturbing the query instance with
        gradient-guided noise, while keeping the shape close to the original.
        
        Parameters
        ----------
        max_iterations : int
                Number of iterations for candidate search.
        """

        
        

        state = []
        query_instance_copy = np.copy(self.query_Instance)
        st = np.std(query_instance_copy, axis=0, ddof=1)
        cfs = []
        mean = [np.mean(query_instance_copy[:, i]) for i in range(len(self.features_name))]
        cov = np.cov(query_instance_copy, rowvar=False)
        noise = np.random.multivariate_normal(mean, cov, size=np.shape(self.query_Instance)[0])

        # Compute initial gradients
        query_instance_reshaped = np.reshape(
                query_instance_copy, (1, self.query_Instance.shape[0], self.query_Instance.shape[1])
        )
        query_instance_tensor = tf.convert_to_tensor(query_instance_reshaped, dtype=tf.float32)
        
        with tf.GradientTape() as tape:
                tape.watch(query_instance_tensor)
                query_instance_prediction = self.model(query_instance_tensor, training=False)
        gradients = tape.gradient(query_instance_prediction, query_instance_tensor)[0]
        noise_scale=[np.max(gradients[:, i]) for i in range(len(self.features_name))]
        gradients=(gradients-np.min(np.abs(gradients)))/(np.max(np.abs(gradients))-np.min(np.abs(gradients)))
        perturbed_values=query_instance_copy
  
        


        #Start iterating
        for iteration in range(max_iterations):
                op = np.random.choice([1, 2]) if (len(state) == 0) else state[-1]

                # Exponentially decaying noise scale
                

                for i in range(len(self.features_name)):
                        perturb = 0.5 * (noise[:, i] * gradients[:, i] * st[i]*noise_scale[i])
                        #perturb = np.clip(perturb, 0, 1)
                        if op == 1:
                                perturbed_values[:, i] += perturb
                        else:
                                perturbed_values[:, i] -= perturb

                # Blend with original to keep shape similarity
                #perturbed_values = alpha * perturbed_values + (1 - alpha) * self.query_Instance
                noise_scale += np.ones(len(noise_scale))*(1 / (iteration + 1))
                # Clip within valid range
                perturbed_values = np.clip(perturbed_values, 0, 1)
                

                # Adaptive smoothing
                win_len = min(5, perturbed_values.shape[0] - 1)  # must be odd
                if win_len % 2 == 0:
                        win_len -= 1
                for i in range(perturbed_values.shape[1]):
                        perturbed_values[:, i] = savgol_filter(perturbed_values[:, i], win_len, 2)

                # Predict CF
                prediction_cf = self.model.predict(
                np.reshape(perturbed_values, (1, self.query_Instance.shape[0], self.query_Instance.shape[1])),
                verbose=0
                )[0]
                

                # Refresh noise
                noise = np.random.multivariate_normal(mean, cov, size=np.shape(self.query_Instance)[0])

                # Check validity depending on direction
                if self.direction == "greater":
                        valid_target = np.all([a > b for a, b in zip([prediction_cf], [self.outputForQueryInstance])])
                else:  # direction == "less"
                        valid_target = np.all([a < b for a, b in zip([prediction_cf], [self.outputForQueryInstance])])

                if not valid_target:
                        if len(selected_cf)!=0:
                                perturbed_values = np.copy(selected_cf[np.random.choice([0, len(selected_cf) - 1])].data)
                        else:
                                if len(cfs) != 0:
                                        perturbed_values = np.copy(cfs[np.random.choice([0, len(cfs) - 1])].data)
                                else:
                                        perturbed_values = np.copy(self.query_Instance)
                        continue

                # Update state and 
                
               

                # Save candidate
                cr=(((np.linalg.norm(prediction_cf - self.outputForQueryInstance))>self.ValidityThresholdValue) and (np.linalg.norm(prediction_cf - self.outputForQueryInstance))<=np.sqrt(len(prediction_cf)))
                if(cr):
                        state.append(op)  
                        cfs.append(Condidate(
                                        query_instance=self.query_Instance,
                                        pr1=self.outputForQueryInstance,
                                        data=np.copy(perturbed_values),
                                        population=cfs,
                                        model=self.model,
                                        direction=self.direction,
                                        problem=self.problem,
                                        rank=iteration)
                                )
                        noise_scale += np.ones(len(noise_scale))*(1 / (iteration + 1))
                if len(cfs) >= self.Total_cf:
                        break
        
        return cfs, gradients, noise, noise_scale, st

    def Denormalization(self,cfs):
        cf=np.copy(cfs)
        for i in range(len(self.features_name)):
                cf[:,i]=cf[:,i]*(self.min_max[i+len(self.features_name)]-self.min_max[i])+self.min_max[i]
        return cf
    def Normalization(self,cf1):
        cf=np.copy(cf1)
        for i in range(len(self.features_name)):
                        cf[:,i]=(cf[:,i]-self.min_max[i])/(self.min_max[i+len(self.features_name)]-self.min_max[i])
        return cf
    




    #------------------------------------------------------------------------------------------------------------------------------
    #-----------------------Visualization-----------------------------------------------------------------------------------------
    #------------------------------------------------------------------------------------------------------------------------------
    
    def Visualize_Cf_Data(self,cfs,minlim=0,maxlim=1.01,location="upper right",metrics=["Current (Ah)","Voltage (V)","Temperature (°C)"]):
                
                n_features=len(self.features_name)
                average_prediction=[np.average(c.prediction) for c in cfs]
                average_prediction.append(np.average(self.outputForQueryInstance))
                n_cfs=len(cfs)
                qr=self.Denormalization(self.query_Instance)

                cmap = cm.get_cmap("RdYlGn", n_cfs+1)

                fig, ax = plt.subplots(n_features, 1, figsize=(6, 8), sharex=False)
                norm = mcolors.Normalize(vmin=min(average_prediction), vmax=max(average_prediction))


                handles, labels = [], []

                for f in range(n_features):
                        for c in range(n_cfs):
                                con=self.Denormalization(cfs[c].data)
                                color = cmap(norm(average_prediction[c]))
                                line, = ax[f].plot(con[:, f], label=f"Cf {c}", color=color,linestyle="dashed")
                                if f == 0:
                                        handles.append(line)
                                        labels.append(f"Cf {c}")
                        color = cmap(norm(average_prediction[-1]))
                        q_line, = ax[f].plot(qr[:, f], label="Query instance", color=color, linewidth=2)
                        if f == 0:
                                handles.append(q_line)
                                labels.append("Query instance")

                        #ax[f].set_title(self.features_name[f])
                        ax[f].set_ylabel(metrics[f])
                        #ax[f].set_ylim(minlim, maxlim)  # global scale

                        # ===== Add inset zoom =====
                        """
                                                if(f!=1):
                                axins = inset_axes(ax[f], width="35%", height="30%", loc=location)
                                for c in range(n_cfs):
                                        con=self.Denormalization(cfs[c].data)
                                        axins.plot(con[:, f], color=colors(c))
                                        axins.plot(qr[:, f], color="red", linewidth=2)

                                        # auto zoom based on min/max for this feature
                                        ymin = min([con[:, f].min() for c in range(n_cfs)] + [qr[:, f].min()])
                                        ymax = max([con[:, f].max() for c in range(n_cfs)] + [qr[:, f].max()])
                                        axins.set_ylim(ymin, ymax)

                                        # show that inset is a zoom (draw connection lines)
                                        mark_inset(ax[f], axins, loc1=2, loc2=4, fc="none", ec="0.5")
                        """

                sm = cm.ScalarMappable(cmap=cmap, norm=norm)
                sm.set_array([])  
                cbar = fig.colorbar(sm, ax=ax, orientation="vertical", fraction=0.02, pad=0.02)
                cbar.set_label("Average SOC")
                fig.legend(handles, labels, loc="upper center", ncol=4)
                #plt.tight_layout(rect=[0, 0, 1, 0.95])
                return fig
    def Visualize_Cf_Prediction(self, cfs):
        average_prediction = [np.average(c.prediction) for c in cfs]
        average_prediction.append(np.average(self.outputForQueryInstance))
        cmap = cm.get_cmap("RdYlGn",len(cfs)+1)
        norm = mcolors.Normalize(vmin=min(average_prediction), vmax=max(average_prediction))

        fig, ax = plt.subplots()
        n_cfs = len(cfs)

        for c in range(n_cfs):
                color = cmap(norm(average_prediction[c]))
                ax.plot(cfs[c].prediction, label=f"Prediction for Cf {c}", color=color,linestyle="dashed")
        
        color = cmap(norm(average_prediction[-1]))
        ax.plot(self.outputForQueryInstance, label="Prediction for query instance", 
                color=color, linewidth=2)

        ax.set_xlabel("Time step")
        ax.set_ylabel("SOC")
        ax.legend()

        # return the figure, not plt
        return fig
    

    def Distribution(self, data: list[Condidate]):
        for c in data:
               c.Update_Diversity(data)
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
        return fig    
    #------------------------------------------------------------------------------------------------------------------------------
    #------------------------------------------------------------------------------------------------------------------------------




    #------------------------------------------------------------------------------------------------------------------------------
    #--------------------------------------------Ontology Part---------------------------------------------------------------------
    #------------------------------------------------------------------------------------------------------------------------------
    def getSelectedCf(self,queryInstance):
        population=[]
        iteration=0
        for cf in queryInstance.hasCounterfactuals:
                        data=np.zeros((self.query_Instance.shape[0],self.query_Instance.shape[1]))
                        i=0
                        for d in cf.hasDataCollection:
                                if(i>=self.query_Instance.shape[0]):
                                        break
                                k=0
                                for _ in range(len(self.features_name)):
                                        data[i][k]=d.hasFeature[k].hasValue[0]
                                        k=k+1
                                i+=1
                        data=self.Normalization(data)                
                        population.append(Condidate(
                                        query_instance=self.query_Instance,
                                        pr1=self.outputForQueryInstance,
                                        data=np.copy(data),
                                        population=[],
                                        model=self.model,
                                        direction=self.direction,
                                        problem=self.problem,
                                        rank=iteration))
                        iteration=iteration+1
        for k in population:
                k.Update_Diversity(population)
        return population
    





    def addCfto_ontology(self,cf_name,queryInstance,Point_uri,Domain_onto,measurementTime,max_iterations=1000,debug=False):
                cf_condidate,cf_prediction=[],[]
                with Domain_onto:
                        selected_cf=self.getSelectedCf(queryInstance)
                        cf_condidates=self.Generate_Candidates(max_iterations=max_iterations,selected_cf=selected_cf)
                        cf_condidates=cf_condidates[0]
                        cfs=[]
                        for b in range(min(5,len(cf_condidates))):
                                cf_condidate,cf_prediction=cf_condidates[b],cf_condidates[b].prediction
                                cf_name = str(uuid.uuid4()).replace("-", "")
                                counterfactual_pred=Domain_onto.CounterfactualPrediction(cf_name+"P") 
                                counterfactual=Domain_onto.Counterfactual(cf_name)
                                j=1
                                cf_condidate2=self.Denormalization(cf_condidate.data)
                                tm=self.timeForQueryInstance[-1]+measurementTime 
                                for i in range(len(cf_condidate2)):
                                        data1=Domain_onto.TimeSeriesCollection(cf_name+str(j)) # give it a unique name
                                        features=[]
                                        fi=0 # give it a unique name
                                        for f in self.features_name:
                                                k=Domain_onto.Feature(f+cf_name+str(j))
                                                k.hasName=[f]
                                                k.hasValue=[float(cf_condidate2[i][fi])]
                                                features.append(k)
                                                fi=fi+1 #provide namce for features
                                        data1.hasFeature=features # add features
                                        t = Domain_onto.imported_ontologies[0].Instant("t" +cf_name+str(j)) # Unique timestamp for each iteration
                                        t.date = self.hours_to_xsd_format(tm)  # Convert time to xsd:dateTime forma
                                                # Assign the timestamp to the collection
                                        data1.hasTimeStamp = [t]
                                        counterfactual.hasDataCollection.append(data1)
                                        j+=1
                                        tm=tm+measurementTime 
                                for i in range(len(cf_prediction)):
                                        data1=Domain_onto.TimeSeriesCollection(cf_name+"p"+str(j)) # give it a unique name
                                        soc=Domain_onto.Feature("SOC"+str(j))
                                        soc.hasName=["SOC"] #provide namce for features
                                        soc.hasValue=[float(cf_prediction[i])] #get current value
                                        data1.hasFeature=[soc] # add features
                                        t = Domain_onto.imported_ontologies[0].Instant("t" +cf_name+"p"+str(j))  # Unique timestamp for each iteration
                                        t.date = self.hours_to_xsd_format(tm)  # Convert time to xsd:dateTime forma
                                        # Assign the timestamp to the collection
                                        data1.hasTimeStamp = [t]
                                        counterfactual_pred.hasDataCollection.append(data1)
                                        j+=1
                                        tm+=measurementTime

                                counterfactual.hasCFPrediction=[counterfactual_pred]
                                counterfactual.hasProximityDistance=[float(cf_condidate.prox)]
                                counterfactual.hasSparsityValue=[float(cf_condidate.sparcity)]
                                counterfactual.hasDiversityValue=[float(cf_condidate.diversity)]
                                counterfactual.hasValidityValue=[float(cf_condidate.validity)]
                                #counterfactual.isSelected=[False]
                                #queryInstance.hasCounterfactuals.append(counterfactual)
                                criterion1 = Domain_onto.DomainSpecification(cf_name+"DomainSpecification")
                                criterion2 = Domain_onto.ProximityProperty(cf_name+"ProximityProperty")
                                criterion3 = Domain_onto.SparsityProperty(cf_name+"SparsityProperty")
                                criterion4 = Domain_onto.DiversityProperty(cf_name+"DiversityProperty")
                                criterion5 = Domain_onto.ValidityProperty(cf_name+"ValidityProperty")


                                temp_spec = Domain_onto.TemperatureRangeSpecification(cf_name+"_TempSpec")
                                current_spec = Domain_onto.CurrentRangeSpecification(cf_name+"_CurrentSpec")
                                voltage_spec = Domain_onto.VoltageRangeSpecification(cf_name+"_VoltageSpec")
                                voltageSOC_spec = Domain_onto.VoltageSOCSpecification(cf_name+"_VoltageSOCSpec")
                                counterfactual.followsDataSpecification=[temp_spec,current_spec,voltage_spec,voltageSOC_spec]

                                #criterion1.IsRespected=[True] #assuming that domainSpecification are respected
                                
                                criterion3.hasSparsityThresholdValue = [self.SparsityThresholdValue]
                                criterion2.hasProximityThresholdValue = [self.ProximityThresholdValue]
                                criterion5.hasDesiredDirection = [self.direction] 
                                criterion5.hasValidityThresholdValue = [self.ValidityThresholdValue] 
                                criterion4.hasDiversityThresholdValue = [self.DiversityThresholdValue]
                                counterfactual.Follow = [criterion1, criterion2,criterion3,criterion4,criterion5]
                                Point_uri.hasData.append(counterfactual)
                                #sync_reasoner_pellet([Domain_onto],infer_data_property_values=False,infer_property_values=False,debug=debug)
                        sync_reasoner_pellet([Domain_onto],infer_data_property_values=True,infer_property_values=True,debug=debug)

                                #sync_reasoner([Domain_onto],infer_data_property_values=True,infer_property_values=True,debug=debug)
                                #for k in self.Point_uri.followsManufactureSpecification:
                             

                                #for k in self.Point_uri.followsDataSpecification:
                                #k.IsValide=[]
                        Point_uri.hasData=[]
                        """
                                 for cf in queryInstance.hasCounterfactuals:
                                        if(not cf.isSelected[0] ):
                                                for cr in cf.Follow:
                                                        destroy_entity(cr)
                                                destroy_entity(cf)
                        """
                        queryInstance.hasCounterfactuals=Domain_onto.SelectedCounterfactual.instances()
                        
                return cf_condidate,cf_prediction
        
        
        

    

    def hours_to_xsd_format(self,hours):
        # Calculate days, hours, minutes, and seconds
        total_seconds = int(hours * 3600)  # Convert hours to seconds
        days, remainder = divmod(total_seconds, 86400)  # Seconds in a day: 86400
        hrs, remainder = divmod(remainder, 3600)  # Seconds in an hour: 3600
        mins, secs = divmod(remainder, 60)  # Seconds in a minute: 60
        return f"{days} days {hrs:02}:{mins:02}:{secs:02}"


    def Generate(self,Domain_onto,Point_uri,max_iterations=1000,debug=False):                                                          
        with Domain_onto:
                nameForQueryInstance1="qi1"
                queryInstance=Domain_onto.QueryInstance(nameForQueryInstance1) 
                j=1
                for i in range(len(self.query_Instance)):
                        data1=Domain_onto.TimeSeriesCollection(nameForQueryInstance1+str(j))
                        features=[]
                        fi=0 # give it a unique name
                        for f in self.features_name:
                                k=Domain_onto.Feature(f+nameForQueryInstance1+str(j))
                                k.hasName=[f]
                                k.hasValue=[float(self.query_Instance[i][fi])]
                                features.append(k) #provide namce for features
                        data1.hasFeature=features # add features
                        t = Domain_onto.imported_ontologies[0].Instant("t" +nameForQueryInstance1+str(j))  # Unique timestamp for each iteration
                        t.date = self.hours_to_xsd_format(self.timeForQueryInstance[i])  # Convert time to xsd:dateTime forma
                        # Assign the timestamp to the collection
                        data1.hasTimeStamp = [t]
                        queryInstance.hasDataCollection.append(data1)
                        j+=1
        #calculating the timesteps:
        measurementTime=np.mean(np.diff(self.timeForQueryInstance))
        with Domain_onto:
                name="qip1"
                queryInstancep=Domain_onto.QueryInstancePrediction(name) 
                j=1
                tm=self.timeForQueryInstance[-1]+measurementTime
                for i in range(len(self.outputForQueryInstance)):
                        data1=Domain_onto.TimeSeriesCollection(name+str(j)) # give it a unique name
                        output=Domain_onto.Feature("SOC"+name+str(j))
                        output.hasName=["SOC"] #provide namce for features
                        output.hasValue=[float(self.outputForQueryInstance[i])] #get current value
                        data1.hasFeature=[output] # add features
                        t = Domain_onto.imported_ontologies[0].Instant("t" +name+str(j))  # Unique timestamp for each iteration
                        t.date = self.hours_to_xsd_format(tm)  # Convert time to xsd:dateTime forma
                        # Assign the timestamp to the collection
                        data1.hasTimeStamp = [t]
                        queryInstancep.hasDataCollection.append(data1)
                        j+=1
                        tm+=measurementTime
                queryInstance.hasQueryInstancePrediction=[queryInstancep]
        print("The query instance has been added to the ontology \n")
        #------------------------------------------------------------------
        #Generating counterfac--tuals
        #states=self.addCfto_ontology(cf_name="cf"+str(len(queryInstance.hasCounterfactuals)+1),queryInstance=queryInstance,measurementTime=measurementTime,Domain_onto=Domain_onto,Point_uri=Point_uri,max_iterations=max_iterations,debug=debug)
        try:
                k=0
                while(len(self.getSelectedCf(queryInstance))<self.Total_cf and k<=max_iterations ):
                        k+=1
                        states=self.addCfto_ontology(cf_name="cf"+str(len(queryInstance.hasCounterfactuals)+1),queryInstance=queryInstance,measurementTime=measurementTime,Domain_onto=Domain_onto,Point_uri=Point_uri,max_iterations=max_iterations,debug=debug)
                        

        except (KeyboardInterrupt):
                print("the process was interupt")
                return Domain_onto,self.getSelectedCf(queryInstance)
        finally:
                return Domain_onto,self.getSelectedCf(queryInstance)
    




  



    

    


