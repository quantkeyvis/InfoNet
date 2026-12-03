from rdflib import Graph
#from owlready2 import *


#Initialize Graph
g = Graph()

#Parsa public data
g.parse('http://www.w3.org/People/Berners-Lee/card')#'http://dpedia.org/resource/Michael_Jackson')


#Loop through the triples in the graph

for index, (sub, pred, obj) in enumerate(g):
	print(sub, pred, obj)
	if index==5:
		break