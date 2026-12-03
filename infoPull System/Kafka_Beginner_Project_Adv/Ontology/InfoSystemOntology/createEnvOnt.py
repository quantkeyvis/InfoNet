from owlready2 import *

# 1. Create a new ontology with an Internationalized Resource Identifier (IRI)
onto = get_ontology("http://test.org")

with onto:
    # 2. Define classes
    class Content(Thing):
        pass

    class Env(Thing): #Consider renaming variable names
        pass

    class Format(Thing):
        pass

    # 3. Define an object property (relationship between classes)
    class takes_drug(ObjectProperty):
        domain = [Person]
        range = [Drug]

    class function_orientation(ObjectProperty):
        domain = [Or([Environment,Input, Transformer])]
        range = [Or([Transformer,Input])]

    class data_trxfr(ObjectProperty):
        domain = [Or([Environment/Processor,Input,Fomat,Source, Transformer])]
        range = [Or([Environment/Processor,Input,Fomat,Source, Transformer])]

    # 4. Define a data property (attribute with a data value)
    class age(DataProperty, FunctionalProperty):
        domain = [Person]
        range = [int]

    # 5. Create individual instances
    john = Person("john_doe")
    john.age = 25

    aspirin = Drug("aspirin")
    john.takes_drug.append(aspirin)

    # 6. Define a dynamic / logical class using restrictions
    class YoungAdult(Person):
        equivalent_to = [Person & age.value(25)]

# 7. Save the ontology to a file
onto.save(file="onto-info.owl", format="rdfxml")

# 8. Run the HermiT reasoner to classify instances automatically
with onto:
    sync_reasoner()

# 9. Check results after reasoning
print("Is John a YoungAdult?", isinstance(john, YoungAdult))
print("John takes:", john.takes_drug)
