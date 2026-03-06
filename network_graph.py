import networkx as nx
import streamlit as st
from pyvis.network import Network

def create_network(texts):

    G = nx.Graph()

    for text in texts:

        words=text.split()

        for i in range(len(words)-1):

            G.add_edge(words[i],words[i+1])

    net = Network(height="600px",width="100%")

    net.from_nx(G)

    net.save_graph("graph.html")

    HtmlFile=open("graph.html","r",encoding="utf-8")

    st.components.v1.html(HtmlFile.read(),height=600)