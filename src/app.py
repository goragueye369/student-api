# fichier: app.py
import streamlit as st
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
import matplotlib.pyplot as plt

# -----------------------------
# 1. Dataset fixe
# -----------------------------
data = {
    'heures_etude': [0,1,2,3,4,5,6,7,8,9,2,3,5,6,7,1,0,4,5,6,3,2,4,5,6,7,1,0,3,4],
    'heures_sommeil':[10,9,8,7,6,7,6,6,7,6,5,6,5,5,6,7,8,7,6,7,8,9,8,9,8,7,10,9,8,7],
    'matieres':[3,4,3,4,5,5,6,6,7,7,4,5,6,6,7,3,2,5,5,6,4,3,5,6,6,7,3,2,4,5],
    'motivation':[1,2,3,4,5,6,7,7,8,8,3,4,5,6,7,2,1,5,6,7,4,3,5,6,7,8,2,1,4,5],
    'reussite':[0,0,0,0,1,1,1,1,1,1,0,0,1,1,1,0,0,1,1,1,0,0,1,1,1,1,0,0,0,1]
}

df = pd.DataFrame(data)

# -----------------------------
# 2. Features et labels
# -----------------------------
X = df[['heures_etude','heures_sommeil','matieres','motivation']]
y = df['reussite']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y
)

# -----------------------------
# 3. Modèle
# -----------------------------
model = LogisticRegression()
model.fit(X_train, y_train)
y_pred_test = model.predict(X_test)
precision = accuracy_score(y_test, y_pred_test)

# -----------------------------
# 4. Interface Streamlit (design amélioré)
# -----------------------------
st.set_page_config(page_title="Prédiction Réussite Étudiant", layout="wide", page_icon="🎓")

st.title("🎓 Prédiction de réussite d'un étudiant")
st.markdown("""
Bienvenue dans l'application de prédiction de réussite.  
Remplissez les informations de l'étudiant pour obtenir une prédiction.
""")

# Utilisation des colonnes pour un design plus clair
col1, col2 = st.columns(2)

with col1:
    heures_etude_input = st.number_input("📝 Heures d'étude par jour", min_value=0, max_value=12, value=5)
    matieres_input = st.number_input("📚 Nombre de matières suivies", min_value=1, max_value=8, value=5)

with col2:
    heures_sommeil_input = st.number_input("🛌 Heures de sommeil par jour", min_value=4, max_value=10, value=7)
    motivation_input = st.number_input("💪 Score de motivation (1-10)", min_value=1, max_value=10, value=5)

# Bouton de prédiction centré
st.markdown("<hr>", unsafe_allow_html=True)
if st.button("✅ Prédire la réussite", key="predict_button"):
    nouvel_etudiant = pd.DataFrame([[heures_etude_input, heures_sommeil_input, matieres_input, motivation_input]],
                                   columns=['heures_etude','heures_sommeil','matieres','motivation'])
    prediction = model.predict(nouvel_etudiant)
    
    # Affichage coloré dans un container
    with st.container():
        if prediction[0] == 1:
            st.success("L'étudiant a de fortes chances de réussir 🎓")
        else:
            st.error("L'étudiant risque d'échouer ⚠️")
        st.info(f"Précision du modèle sur le test : {precision*100:.2f}%")

# -----------------------------
# 5. Visualisation stylée
# -----------------------------
st.markdown("<hr>", unsafe_allow_html=True)
st.subheader("📊 Visualisation des étudiants")

fig, ax = plt.subplots(figsize=(8,5))
colors = df['reussite'].map({0:'red',1:'green'})
ax.scatter(df['heures_etude'], df['heures_sommeil'], c=colors, s=100, alpha=0.7, edgecolors='black')
ax.set_xlabel("Heures d'étude")
ax.set_ylabel("Heures de sommeil")
ax.set_title("Réussite selon étude et sommeil (vert=réussite, rouge=échec)")
st.pyplot(fig)

# Optionnel : afficher le dataset complet dans un expander
with st.expander("Afficher le dataset complet 📄"):
    st.dataframe(df)
