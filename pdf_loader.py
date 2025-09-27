from langchain_community.document_loaders import PyPDFLoader
loader=PyPDFLoader('XV-AMD_An_Explainable_Vision_Transformer_Detection_Framework_for_Age-Related_Macular_Degeneration_Using_Fundus_Imaging.pdf')

docs=loader.load()

print(docs)

