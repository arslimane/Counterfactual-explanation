from owlready2 import *
import numpy as np
import pandas as pd
from tensorflow.keras.models import load_model
from tensorflow.keras.losses import MAE
import matplotlib.pyplot as plt
from datetime import timedelta

import numpy as np
from scipy.signal import savgol_filter
import tensorflow as tf
import random
import uuid

    


class CfGenerating():
    
    def __init__(self,Domain_onto,Point_uri,CEVO,pointOfInterest,timeForPointOfInterest,model,min_max,Total_cf,features_name,problem,direction="DM",ValidityThresholdValue=0.02,SparsityThresholdValue=3,ProximityThresholdValue=0.05,DiversityThresholdValue=0.005):
        self.Domain_onto = Domain_onto
        self.pointOfInterest=pointOfInterest
        self.timeForPointOfInterest=timeForPointOfInterest
        self.model=model
        self.outputForQueryInstance=model.predict(np.reshape(pointOfInterest,(1,np.shape(pointOfInterest)[0],np.shape(pointOfInterest)[1])),verbose=0)[0]
        self.Total_cf=Total_cf
        self.features_name=features_name
        self.problem=problem
        self.direction=direction
        self.ValidityThresholdValue=ValidityThresholdValue
        self.SparsityThresholdValue=SparsityThresholdValue
        self.ProximityThresholdValue=ProximityThresholdValue
        self.DiversityThresholdValue=DiversityThresholdValue
        self.onto=CEVO
        self.Point_uri=Point_uri
        self.min_max=min_max




    def Generate_Candidate2(self,population=[],max_iterations=1000, noise_level=0.01,state=[],noise_scale=1):
   
        # Initialize perturbed values with the original data
        perturbed_values = np.copy(self.pointOfInterest) 
        st=np.std(perturbed_values, axis=0, ddof=1)
        cfs=[]
        estimations=[]
        mean=[np.mean(perturbed_values[:,i])for i in range(len(self.features_name))]
        cov = np.cov(perturbed_values, rowvar=False) 
        noise = np.random.multivariate_normal(mean, cov, size=np.shape(self.pointOfInterest)[0])
        perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
        estimation = self.model.predict(perturbed_values_reshaped, verbose=0)[0]        
        perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
        
        with tf.GradientTape() as tape:
                        tape.watch(perturbed_tensor)
                        prediction = self.model(perturbed_tensor, training=False)
        gradients = tape.gradient(prediction, perturbed_tensor)[0]



        for iteration in range(max_iterations):
                op=np.random.choice([1,2]) if len(state)==0 else state[-1]
                
                for i in range(len(self.features_name)):
                        if(op==1):
                               perturbed_values[:,i] += 0.5*(noise[:,i])*(noise_level)* noise_scale*gradients[:,i]*st[i]
                        else:
                               perturbed_values[:,i] -= 0.5*(noise[:,i])*(noise_level) *noise_scale*gradients[:,i]*st[i]
                noise_scale+=np.exp(-iteration/5)      
                perturbed_values = np.clip(perturbed_values, 0, 1)
                for i in range(perturbed_values.shape[1]):
                        perturbed_values[:, i] = savgol_filter(perturbed_values[:, i], 5, 2)
                estimation = self.model.predict(np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1])), verbose=0)[0]
                noise = np.random.multivariate_normal(mean, cov, size=np.shape(self.pointOfInterest)[0])



        
                if(self.direction=="greater"):
                        valid_target = np.all([a > b for a, b in zip([estimation], [self.outputForQueryInstance])])
                        if not valid_target :
                                if(len(population)!=0):
                                        perturbed_values=population[np.random.choice([0,len(population)-1])] 
                                        perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
                                        perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
                                        with tf.GradientTape() as tape:
                                                tape.watch(perturbed_tensor)
                                                prediction = self.model(perturbed_tensor, training=False)
                                        gradients=tape.gradient(prediction, perturbed_tensor)[0]
                                        gradients = np.max(gradients)+np.min(gradients)-gradients
                                else:
                                        if(len(cfs)!=0):
                                                perturbed_values=cfs[np.random.choice([0,len(cfs)-1])]
                                                perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
                                                perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
                                                with tf.GradientTape() as tape:
                                                        tape.watch(perturbed_tensor)
                                                        prediction = self.model(perturbed_tensor, training=False)
                                                gradients=tape.gradient(prediction, perturbed_tensor)[0]
                                                gradients = np.max(gradients)+np.min(gradients)-gradients
                                        else:
                                                 perturbed_values=np.copy(self.pointOfInterest) 
                                noise_scale+=np.exp(-iteration/5) 
                                continue
                        
                if(self.direction=="less"):
                        valid_target = np.all([a < b for a, b in zip([estimation], [self.outputForQueryInstance])])
                        if not valid_target :
                                if(len(population)!=0):
                                        perturbed_values=population[np.random.choice([0,len(population)-1])] 
                                        perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
                                        perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
                                        with tf.GradientTape() as tape:
                                                tape.watch(perturbed_tensor)
                                                prediction = self.model(perturbed_tensor, training=False)
                                        gradients=tape.gradient(prediction, perturbed_tensor)[0]
                                        gradients = np.max(gradients)+np.min(gradients)-gradients
                                        noise_scale+=0.5
                                else:
                                        if(len(cfs)!=0):
                                                perturbed_values=cfs[np.random.choice([0,len(cfs)-1])]
                                                perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
                                                perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
                                                with tf.GradientTape() as tape:
                                                        tape.watch(perturbed_tensor)
                                                        prediction = self.model(perturbed_tensor, training=False)
                                                gradients=tape.gradient(prediction, perturbed_tensor)[0]
                                                gradients = np.max(gradients)+np.min(gradients)-gradients
                                                noise_scale+=0.5
                                        else:
                                                perturbed_values=np.copy(self.pointOfInterest) 
                                                noise_scale+=np.exp(-iteration/5) 
                                continue

                
                cr=(np.linalg.norm(estimation - self.outputForQueryInstance))>self.ValidityThresholdValue
                if(cr):
                        state.append(op)
                        perturbed_values_reshaped = np.reshape(perturbed_values, (1, self.pointOfInterest.shape[0], self.pointOfInterest.shape[1]))
                        perturbed_tensor = tf.convert_to_tensor(perturbed_values_reshaped, dtype=tf.float32)
                        with tf.GradientTape() as tape:
                                tape.watch(perturbed_tensor)
                                prediction = self.model(perturbed_tensor, training=False)
                        gradients=tape.gradient(prediction, perturbed_tensor)[0]
                        gradients = np.max(gradients)+np.min(gradients)-gradients
                        cfs.append(perturbed_values)
                        estimations.append(estimation)  
                if(len(cfs)>=self.Total_cf):
                               break        
                
                       
                
        

        return cfs, estimations, gradients, noise,state,noise_scale


        #Function that calcyulate the counterfactual properties for the generated CF
    def Calculate_Properties(self,Cf,population,cfp):
        pr1=self.outputForQueryInstance
        pr2=cfp
        flip=0
        data=Cf
        query_instance=self.pointOfInterest
        if(self.problem=="binary-classification"):
                c1=int(np.array(pr1).flatten()[0]>0.5)
                c2=int(np.array(pr2).flatten()[0]>0.5)
                flip=int(c1!=c2)
        if self.problem == "multi-classification":
                c1 = np.argmax(np.array(pr1).flatten())
                c2 = np.argmax(np.array(pr2).flatten())
                flip = int(c1 != c2)
        n=np.sqrt(np.shape(data)[0]*np.shape(data)[1])
        prox = (np.linalg.norm(query_instance - data)/n)
                # Enforce the target bound
        if self.direction == "greater":
                valid_target = np.all([a > b for a, b in zip([pr2], [pr1])])
        elif self.direction == "less":
                valid_target = np.all([a < b for a, b in zip([pr2], [pr1])])
        else:
                valid_target = (flip==1)  # Invalid direction
                
        k=[np.sum(np.abs(query_instance[:,i]-data[:,i]))/np.shape(data)[0] for i in range(np.shape(data)[1])]
        sparcity=0
        for i in k:
                if(i>1e-6):
                        sparcity=sparcity+1        
        validity = (np.linalg.norm(pr1 - pr2))+flip  if valid_target else 0
        diversity = (np.linalg.norm(population[0]-data)/n) if(len(population)!=0) else 3
        for i in range(len(population)):
                d =  (np.linalg.norm(population[i]-data)/n)
                if(diversity>d):
                        diversity=d

        fitness =  np.inf if(validity ==0) else (prox/validity)

        prox= prox
        fitness=fitness
        prox=prox
        validity=validity
        diversity=diversity
        sparcity=sparcity
        return prox,validity,diversity,sparcity

    def hours_to_xsd_format(self,hours):
        # Calculate days, hours, minutes, and seconds
        total_seconds = int(hours * 3600)  # Convert hours to seconds
        days, remainder = divmod(total_seconds, 86400)  # Seconds in a day: 86400
        hrs, remainder = divmod(remainder, 3600)  # Seconds in an hour: 3600
        mins, secs = divmod(remainder, 60)  # Seconds in a minute: 60
        
        # Format in xsd:dateTime style
        return f"{days} days {hrs:02}:{mins:02}:{secs:02}"
    def getSelectedCf(self,queryInstance):
        population=[]
        for cf in queryInstance.hasCounterfactuals:
                if cf.isSelected:
                        data=np.zeros((self.pointOfInterest.shape[0],self.pointOfInterest.shape[1]))
                        i=0
                        for d in cf.hasDataCollection:
                                if(i>=self.pointOfInterest.shape[0]):
                                        break
                                k=0
                                for _ in range(len(self.features_name)):
                                        data[i][k]=d.hasFeature[k].hasValue[0]
                                        k=k+1
                                i+=1
                        data=self.Normalization(data,self.min_max)                
                        population.append(data)
        return population
    
    def Denormalization(self,cf1,min_max):
        cf=np.copy(cf1)
        for i in range(len(self.features_name)):
                cf[:,i]=cf[:,i]*(min_max[i+len(self.features_name)]-min_max[i])+min_max[i]
        return cf
    def Normalization(self,cf1,min_max):
        cf=np.copy(cf1)

        for i in range(len(self.features_name)):
                cf[:,i]=(cf[:,i]-min_max[i])/(min_max[i+len(self.features_name)]-min_max[i])
        return cf
           
           
    

    def addCfto_ontology(self,cf_name,queryInstance,measurementTime,max_iterations, noise_level,debug=False,states=[]):
        cf_condidate,cf_prediction=[],[]
        with self.onto:
                population=self.getSelectedCf(queryInstance)
                n=0
                state,noise_scale=([],1) if (len(states)==0) else ([states[-1][0]],states[-1][1])
                cf_condidates,cf_predictions,_,_,state,noise_scale=self.Generate_Candidate2(population=population,max_iterations=max_iterations, noise_level=noise_level,state=state,noise_scale=noise_scale) 
                states.append((state,noise_scale))
                for b in range(len(cf_condidates)):
                        cf_condidate,cf_prediction=cf_condidates[b],cf_predictions[b]
                        n=n+1
                        cf_name = str(uuid.uuid4()).replace("-", "")
                        counterfactual_pred=self.onto.CounterfactualPrediction(cf_name+"P") 
                        counterfactual=self.onto.Counterfactual(cf_name)
                        population=self.getSelectedCf(queryInstance)
                        prox,validity,diversity,sparcity=self.Calculate_Properties(cf_condidate,population,cf_prediction)
                        j=1
                        cf_condidate2=self.Denormalization(cf_condidate,self.min_max)
                        tm=self.timeForPointOfInterest[-1]+measurementTime 
                        for i in range(len(cf_condidate2)):
                                data1=self.onto.TimeSeriesCollection(cf_name+str(j)) # give it a unique name
                                features=[]
                                fi=0 # give it a unique name
                                for f in self.features_name:
                                        k=self.onto.Feature(f+cf_name+str(j))
                                        k.hasName=[f]
                                        k.hasValue=[float(cf_condidate2[i][fi])]
                                        features.append(k)
                                        fi=fi+1 #provide namce for features
                                data1.hasFeature=features # add features
                                t = self.onto.imported_ontologies[0].Instant("t" +cf_name+str(j)) # Unique timestamp for each iteration
                                t.date = self.hours_to_xsd_format(tm)  # Convert time to xsd:dateTime forma
                                        # Assign the timestamp to the collection
                                data1.hasTimeStamp = [t]
                                counterfactual.hasDataCollection.append(data1)
                                j+=1
                                tm=tm+measurementTime 
                        for i in range(len(cf_prediction)):
                                data1=self.onto.TimeSeriesCollection(cf_name+"p"+str(j)) # give it a unique name
                                soc=self.onto.Feature("outPut"+str(j))
                                soc.hasName=["outPut"] #provide namce for features
                                soc.hasValue=[float(cf_prediction[i])] #get current value
                                data1.hasFeature=[soc] # add features
                                t = self.onto.imported_ontologies[0].Instant("t" +cf_name+"p"+str(j))  # Unique timestamp for each iteration
                                t.date = self.hours_to_xsd_format(tm)  # Convert time to xsd:dateTime forma
                                # Assign the timestamp to the collection
                                data1.hasTimeStamp = [t]
                                counterfactual_pred.hasDataCollection.append(data1)
                                j+=1
                                tm+=measurementTime

                        counterfactual.hasCFPrediction=[counterfactual_pred]
                        counterfactual.hasProximityDistance=[float(prox)]
                        counterfactual.hasSparsityValue=[float(sparcity)]
                        counterfactual.hasDiversityValue=[float(diversity)]
                        counterfactual.hasValidityValue=[float(validity)]
                        #counterfactual.isSelected=[False]
                        queryInstance.hasCounterfactuals.append(counterfactual)
                        criterion1 = self.onto.DomainSpecification(cf_name+"DomainSpecification")
                        criterion2 = self.onto.ProximityProperty(cf_name+"ProximityProperty")
                        criterion3 = self.onto.SparsityProperty(cf_name+"SparsityProperty")
                        criterion4 = self.onto.DiversityProperty(cf_name+"DiversityProperty")
                        criterion5 = self.onto.ValidityProperty(cf_name+"ValidityProperty")
                        #criterion1.IsRespected=[True] #assuming that domainSpecification are respected
                        self.Point_uri.hasData=[counterfactual]
                        criterion3.hasSparsityThresholdValue = [self.SparsityThresholdValue]
                        criterion2.hasProximityThresholdValue = [self.ProximityThresholdValue]
                        criterion5.hasDesiredDirection = [self.direction] 
                        criterion5.hasValidityThresholdValue = [self.ValidityThresholdValue] 
                        criterion4.hasDiversityThresholdValue = [self.DiversityThresholdValue]
                        counterfactual.Follow = [criterion1, criterion2,criterion3,criterion4,criterion5]
                        sync_reasoner_pellet([self.Domain_onto,self.onto],infer_data_property_values=True,infer_property_values=True,debug=debug)
                        #for k in self.Point_uri.followsManufactureSpecification:
                        for prop in self.Domain_onto.object_properties():
                                if hasattr(self.Point_uri, prop.name):
                                        if(prop.name!="hasData"):
                                                values = getattr(self.Point_uri, prop.name)
                                                if values:
                                                        for k in values:
                                                                k.IsValide=[]

                        #for k in self.Point_uri.followsDataSpecification:
                        #k.IsValide=[]
                        self.Point_uri.hasData=[]
                        for cf in queryInstance.hasCounterfactuals:
                                if(not cf.isSelected[0] ):
                                        for cr in cf.Follow:
                                                destroy_entity(cr)
                                        destroy_entity(cf)
                        if (len(queryInstance.hasCounterfactuals)>= self.Total_cf):
                               break
        return cf_condidate,cf_prediction,states
    def Generate(self,max_iterations=1000,noise_level=0.01,debug=False):
        #making the link between our ontolgy and the user ontology--------- 
        #with self.onto:
                #class hasData(ObjectProperty):
                        #domain = [Point_uri]  
                        #range = [self.onto["TimeSeriesData"]]  
                #self.onto["QueryInstance"].=Point_uri
        #------------------------------------------------------------------
        #adding the query instance to the ontology
        

        #self.onto.imported_ontologies.append(self.Domain_onto)                                                                
        with self.onto:
                nameForQueryInstance1="qi1"
                queryInstance=self.onto.QueryInstance(nameForQueryInstance1) 
                j=1
                for i in range(len(self.pointOfInterest)):
                        data1=self.onto.TimeSeriesCollection(nameForQueryInstance1+str(j))
                        features=[]
                        fi=0 # give it a unique name
                        for f in self.features_name:
                                k=self.onto.Feature(f+nameForQueryInstance1+str(j))
                                k.hasName=[f]
                                k.hasValue=[float(self.pointOfInterest[i][fi])]
                                features.append(k) #provide namce for features
                        data1.hasFeature=features # add features
                        t = self.onto.imported_ontologies[0].Instant("t" +nameForQueryInstance1+str(j))  # Unique timestamp for each iteration
                        t.date = self.hours_to_xsd_format(self.timeForPointOfInterest[i])  # Convert time to xsd:dateTime forma
                        # Assign the timestamp to the collection
                        data1.hasTimeStamp = [t]
                        queryInstance.hasDataCollection.append(data1)
                        j+=1
        #calculating the timesteps:
        measurementTime=np.mean(np.diff(self.timeForPointOfInterest))
        with self.onto:
                name="qip1"
                queryInstancep=self.onto.QueryInstancePrediction(name) 
                j=1
                tm=self.timeForPointOfInterest[-1]+measurementTime
                for i in range(len(self.outputForQueryInstance)):
                        data1=self.onto.TimeSeriesCollection(name+str(j)) # give it a unique name
                        output=self.onto.Feature("output"+name+str(j))
                        output.hasName=["output"] #provide namce for features
                        output.hasValue=[float(self.outputForQueryInstance[i])] #get current value
                        data1.hasFeature=[output] # add features
                        t = self.onto.imported_ontologies[0].Instant("t" +name+str(j))  # Unique timestamp for each iteration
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
        try:
                k=0
                states=[]
                while(len(queryInstance.hasCounterfactuals)<self.Total_cf and k<=max_iterations ):
                        k+=1
                        _,_,states=self.addCfto_ontology(cf_name="cf"+str(len(queryInstance.hasCounterfactuals)+1),queryInstance=queryInstance,measurementTime=measurementTime,max_iterations=max_iterations,noise_level=noise_level,debug=debug,states=states)

        except (KeyboardInterrupt):
                print("the process was interupt")
                return self.onto,self.getSelectedCf(queryInstance)
        finally:
                return self.onto,self.getSelectedCf(queryInstance)
        
        
        

    







    

    


