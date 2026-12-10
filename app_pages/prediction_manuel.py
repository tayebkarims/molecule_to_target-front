import streamlit as st

from rdkit import Chem
from rdkit.Chem import AllChem
from stmol import showmol
import py3Dmol
import streamlit as st
import requests
import plotly.graph_objects as go


url = st.secrets["URL"]
prediction = None


st.header(" Molecule To Target - Prédicteur d'affinité", divider=True)


col1, col2 = st.columns(2)

with col1:
    dictionnaire_smile ={
        "Adrénaline" : "CNCC(C1=CC(=C(C=C1)O)O)O",
        "Ibuprofène" : "CC(C)CC1=CC=C(C=C1)C(C)C(=O)O",
        "Sérotonine (vu dans le test)" : "C1=CC2=C(C=C1O)C(=CN2)CCN",
        "Efegatran (vu dans le test)" : "CN[C@H](Cc1ccccc1)C(=O)N1CCC[C@H]1C(=O)N[C@H](C=O)CCCNC(=N)N",
        "Fluoxétine (vu dans le test)" : "CNCCC(Oc1ccc(C(F)(F)F)cc1)c1ccccc1",
        "NO NAME" : "c1ccc2c(c1)OCCO2",
        "Aspirine" : "CC(=O)OC1=CC=CC=C1C(=O)O",
        "Paracétamol" : "CC(=O)NC1=CC=C(C=C1)O",
        "Caféine" : "CN1C=NC2=C1C(=O)N(C(=O)N2C)C",
        "Nicotine" : "CN1CCCC1C2=CN=CC=C2",
        "Dopamine" : "C1=CC(=C(C=C1CCN)O)O",
        "Mélatonine" : "CC(=O)NCCC1=CNC2=C1C=C(C=C2)OC",
        "Atorvastatine" : "CC(C)C1=C(C(=C(N1CCC(CC(CC(=O)O)O)O)C2=CC=C(C=C2)F)C3=CC=CC=C3)C(=O)NC4=CC=CC=C4"
    }
    smile = ("CC(=O)OC1=CC=CC=C1C(=O)O","CC(=O)O","CN1C=NC2=C1C(=O)N(C(=O)N2C)C")
    recepteur = ("CHEMBL2094257", "CHEMBL1787", "CHEMBL612808","CHEMBL1798", "CHEMBL614352", "CHEMBL1781", "CHEMBL1782", "CHEMBL1785",  "CHEMBL1790", "CHEMBL1792",  "CHEMBL1800", "CHEMBL1801", "CHEMBL1804", "CHEMBL1805", "CHEMBL1806", "CHEMBL1808", "CHEMBL1811", "CHEMBL1817", "CHEMBL1821", "CHEMBL1822", "CHEMBL1825", "CHEMBL1827", "CHEMBL1833", "CHEMBL1835", "CHEMBL1836", "CHEMBL1853", "CHEMBL1855", "CHEMBL1856", "CHEMBL1860", "CHEMBL1867", "CHEMBL1870", "CHEMBL1873", "CHEMBL1875", "CHEMBL1878", "CHEMBL1881", "CHEMBL1889", "CHEMBL1892", "CHEMBL1898", "CHEMBL1899", "CHEMBL1900", "CHEMBL1901", "CHEMBL1902", "CHEMBL1907", "CHEMBL1907589", "CHEMBL1907594", "CHEMBL1907598", "CHEMBL1907599", "CHEMBL1910", "CHEMBL1913", "CHEMBL1914", "CHEMBL1916", "CHEMBL1917", "CHEMBL1918", "CHEMBL1929", "CHEMBL1941", "CHEMBL1942", "CHEMBL1944", "CHEMBL1945", "CHEMBL1946", "CHEMBL1947", "CHEMBL1949", "CHEMBL1951", "CHEMBL1952", "CHEMBL1966", "CHEMBL1973", "CHEMBL1977", "CHEMBL1978", "CHEMBL1983", "CHEMBL1985", "CHEMBL1987", "CHEMBL1994", "CHEMBL1995", "CHEMBL2001", "CHEMBL2002", "CHEMBL2003", "CHEMBL2004", "CHEMBL2008", "CHEMBL2009", "CHEMBL2014", "CHEMBL202", "CHEMBL2024", "CHEMBL2028", "CHEMBL203", "CHEMBL2034", "CHEMBL2035", "CHEMBL2039", "CHEMBL204", "CHEMBL2047", "CHEMBL2049", "CHEMBL205", "CHEMBL2055", "CHEMBL2056", "CHEMBL2060", "CHEMBL2061", "CHEMBL2063", "CHEMBL2069", "CHEMBL208", "CHEMBL2085", "CHEMBL209", "CHEMBL2093863", "CHEMBL2093869", "CHEMBL2093872", "CHEMBL2094", "CHEMBL2094108", "CHEMBL2094109", "CHEMBL2094118", "CHEMBL2094120", "CHEMBL2094121", "CHEMBL2094122", "CHEMBL2094124", "CHEMBL2094125", "CHEMBL2094130", "CHEMBL2094132", "CHEMBL2094251", "CHEMBL2094253", "CHEMBL2094254", "CHEMBL2094255", "CHEMBL2094256",  "CHEMBL2094268", "CHEMBL2095150", "CHEMBL2095152", "CHEMBL2095153", "CHEMBL2095156", "CHEMBL2095158", "CHEMBL2095160", "CHEMBL2095164", "CHEMBL2095165", "CHEMBL2095180", "CHEMBL2095182", "CHEMBL2095184", "CHEMBL2095185", "CHEMBL2095190", "CHEMBL2095194", "CHEMBL2095198", "CHEMBL2095200", "CHEMBL2095203", "CHEMBL2095215", "CHEMBL2095219", "CHEMBL2095226", "CHEMBL2095227", "CHEMBL2096661", "CHEMBL2096670", "CHEMBL2096675", "CHEMBL2096905", "CHEMBL2096909", "CHEMBL2096972", "CHEMBL2096973", "CHEMBL2096991", "CHEMBL2097", "CHEMBL210", "CHEMBL2104", "CHEMBL2109241", "CHEMBL211", "CHEMBL2111337", "CHEMBL2111357", "CHEMBL2111384", "CHEMBL2111438", "CHEMBL2111463", "CHEMBL2118", "CHEMBL2123", "CHEMBL2127", "CHEMBL213", "CHEMBL2136", "CHEMBL2139", "CHEMBL214", "CHEMBL215", "CHEMBL216", "CHEMBL2167", "CHEMBL217", "CHEMBL2179", "CHEMBL218", "CHEMBL2182", "CHEMBL219", "CHEMBL220", "CHEMBL221", "CHEMBL223", "CHEMBL224", "CHEMBL2247", "CHEMBL225", "CHEMBL226", "CHEMBL2264", "CHEMBL227", "CHEMBL2273", "CHEMBL2275", "CHEMBL228", "CHEMBL229", "CHEMBL230", "CHEMBL231", "CHEMBL2310", "CHEMBL2319", "CHEMBL232", "CHEMBL2327", "CHEMBL233", "CHEMBL2334", "CHEMBL2335", "CHEMBL234", "CHEMBL2346", "CHEMBL236", "CHEMBL2362997", "CHEMBL237", "CHEMBL2373", "CHEMBL2374", "CHEMBL238", "CHEMBL2386", "CHEMBL2409", "CHEMBL2413", "CHEMBL2414", "CHEMBL2437", "CHEMBL244", "CHEMBL245", "CHEMBL246", "CHEMBL248", "CHEMBL2487", "CHEMBL249", "CHEMBL2492", "CHEMBL250", "CHEMBL251", "CHEMBL252", "CHEMBL2520", "CHEMBL2522", "CHEMBL253", "CHEMBL2531", "CHEMBL254", "CHEMBL255", "CHEMBL256", "CHEMBL2581", "CHEMBL259", "CHEMBL2608", "CHEMBL261", "CHEMBL2633", "CHEMBL264", "CHEMBL2664", "CHEMBL2665", "CHEMBL2675", "CHEMBL268", "CHEMBL2736", "CHEMBL2738", "CHEMBL274", "CHEMBL2754", "CHEMBL278", "CHEMBL2782", "CHEMBL2789", "CHEMBL279", "CHEMBL280", "CHEMBL2815", "CHEMBL283", "CHEMBL284", "CHEMBL2845", "CHEMBL286", "CHEMBL2864", "CHEMBL287", "CHEMBL2870", "CHEMBL2888", "CHEMBL2912", "CHEMBL2916", "CHEMBL2940", "CHEMBL2954", "CHEMBL298", "CHEMBL2998", "CHEMBL3004", "CHEMBL3012", "CHEMBL3047", "CHEMBL3054", "CHEMBL3070", "CHEMBL3087", "CHEMBL3088", "CHEMBL3092", "CHEMBL3093", "CHEMBL3102", "CHEMBL3106", "CHEMBL3155", "CHEMBL3157", "CHEMBL3161", "CHEMBL3171", "CHEMBL3178", "CHEMBL3179", "CHEMBL3189", "CHEMBL3190", "CHEMBL3202", "CHEMBL321", "CHEMBL3243", "CHEMBL3295", "CHEMBL3308", "CHEMBL332", "CHEMBL333", "CHEMBL335", "CHEMBL3371", "CHEMBL3396", "CHEMBL3402", "CHEMBL3426", "CHEMBL3473", "CHEMBL3474", "CHEMBL3475", "CHEMBL3514", "CHEMBL3521", "CHEMBL3522", "CHEMBL3559", "CHEMBL3568", "CHEMBL3572", "CHEMBL3575", "CHEMBL3590", "CHEMBL3592", "CHEMBL3593", "CHEMBL3594", "CHEMBL3595", "CHEMBL3636", "CHEMBL3650", "CHEMBL3663", "CHEMBL3683", "CHEMBL3684", "CHEMBL3706", "CHEMBL3710", "CHEMBL372", "CHEMBL3731", "CHEMBL3735", "CHEMBL3759", "CHEMBL3764", "CHEMBL3772", "CHEMBL3776", "CHEMBL3795", "CHEMBL3798", "CHEMBL382", "CHEMBL383", "CHEMBL3837", "CHEMBL384", "CHEMBL385", "CHEMBL3869", "CHEMBL387", "CHEMBL388", "CHEMBL3880", "CHEMBL3890", "CHEMBL3891", "CHEMBL3898", "CHEMBL390", "CHEMBL3911", "CHEMBL392", "CHEMBL3921", "CHEMBL3923", "CHEMBL394", "CHEMBL395", "CHEMBL396", "CHEMBL3965", "CHEMBL397", "CHEMBL3972", "CHEMBL3974", "CHEMBL3976", "CHEMBL398", "CHEMBL399", "CHEMBL3991", "CHEMBL3997", "CHEMBL400", "CHEMBL4016", "CHEMBL4018", "CHEMBL402", "CHEMBL4068", "CHEMBL4069", "CHEMBL4071", "CHEMBL4072", "CHEMBL4073", "CHEMBL4080", "CHEMBL4128", "CHEMBL4135", "CHEMBL4176", "CHEMBL4178", "CHEMBL4181", "CHEMBL4235", "CHEMBL4284", "CHEMBL4315", "CHEMBL4338", "CHEMBL4393", "CHEMBL4398", "CHEMBL4426", "CHEMBL4427", "CHEMBL4429", "CHEMBL4445", "CHEMBL4465", "CHEMBL4481", "CHEMBL4502", "CHEMBL4550", "CHEMBL4561", "CHEMBL4588", "CHEMBL4607", "CHEMBL4608", "CHEMBL4611", "CHEMBL4618", "CHEMBL4625", "CHEMBL4644", "CHEMBL4703", "CHEMBL4714", "CHEMBL4777", "CHEMBL4791", "CHEMBL4794", "CHEMBL4796", "CHEMBL4801", "CHEMBL4803", "CHEMBL4804", "CHEMBL4805", "CHEMBL4822", "CHEMBL4867", "CHEMBL4875", "CHEMBL4942", "CHEMBL4959", "CHEMBL5137", "CHEMBL5378", "CHEMBL612250", "CHEMBL612262", "CHEMBL612263", "CHEMBL612264", "CHEMBL612517", "CHEMBL612518", "CHEMBL612519", "CHEMBL612544", "CHEMBL612555", "CHEMBL612700", "CHEMBL612794", "CHEMBL612796",  "CHEMBL612809", "CHEMBL613102", "CHEMBL613107", "CHEMBL613505", "CHEMBL613508", "CHEMBL613510", "CHEMBL613546", "CHEMBL613827", "CHEMBL613829", "CHEMBL613834", "CHEMBL613854", "CHEMBL613855", "CHEMBL613859", "CHEMBL613860", "CHEMBL613892", "CHEMBL613971", "CHEMBL613977", "CHEMBL613978", "CHEMBL613979", "CHEMBL613984", "CHEMBL613994", "CHEMBL614004", "CHEMBL614010", "CHEMBL614021", "CHEMBL614023", "CHEMBL614024", "CHEMBL614032", "CHEMBL614039", "CHEMBL614056", "CHEMBL614057", "CHEMBL614058", "CHEMBL614067", "CHEMBL614069", "CHEMBL614070", "CHEMBL614071", "CHEMBL614078", "CHEMBL614096", "CHEMBL614097", "CHEMBL614127", "CHEMBL614133", "CHEMBL614140", "CHEMBL614149", "CHEMBL614163", "CHEMBL614176", "CHEMBL614177", "CHEMBL614181", "CHEMBL614184", "CHEMBL614213", "CHEMBL614214", "CHEMBL614245", "CHEMBL614246", "CHEMBL614247", "CHEMBL614255", "CHEMBL614266", "CHEMBL614273", "CHEMBL614280", "CHEMBL614281", "CHEMBL614284", "CHEMBL614285", "CHEMBL614300", "CHEMBL614317", "CHEMBL614335", "CHEMBL614343",  "CHEMBL614354", "CHEMBL614361", "CHEMBL614387", "CHEMBL614389", "CHEMBL614390", "CHEMBL614391", "CHEMBL614392", "CHEMBL614393", "CHEMBL614455", "CHEMBL614462", "CHEMBL614476", "CHEMBL614478", "CHEMBL614487", "CHEMBL614515", "CHEMBL614516", "CHEMBL614519", "CHEMBL614533", "CHEMBL614540", "CHEMBL614548", "CHEMBL614561", "CHEMBL614580", "CHEMBL614590", "CHEMBL614610", "CHEMBL614645", "CHEMBL614647", "CHEMBL614649", "CHEMBL614666", "CHEMBL614697", "CHEMBL614709", "CHEMBL614721", "CHEMBL614732", "CHEMBL614734", "CHEMBL614735", "CHEMBL614740", "CHEMBL614774", "CHEMBL614788", "CHEMBL614802", "CHEMBL614805", "CHEMBL614806", "CHEMBL614860", "CHEMBL614882", "CHEMBL614885", "CHEMBL614886", "CHEMBL614905", "CHEMBL614906", "CHEMBL614908", "CHEMBL614909", "CHEMBL614914", "CHEMBL614917", "CHEMBL614919", "CHEMBL614922", "CHEMBL614925", "CHEMBL614927", "CHEMBL614928", "CHEMBL614930", "CHEMBL614935", "CHEMBL614997", "CHEMBL615012", "CHEMBL615014")
    std_type = ("EC50 (Activation)","KI (Affinité)","IC50 (Inhibition)","Kd (Dissociation)","ED50","AC50")


    smile_input = st.text_input(
        "*Ajouter manuellement votre molécule au format SMILES", value="CCO"
    )
    # # name_smile_input = st.text_input(
    # #         "*Ajouter le nom de votre molécule",
    # #     )
    # if smile_input != None  : #and name_smile_input != None
    #     #dictionnaire_smile[name_smile_input] = smile_input
    #    option_smile = smile_input
    st.badge(smile_input, icon=":material/check:", color="green")

    # #else:
    # option_smile = st.selectbox(
    #             "Choisissez la molécule a tester ",
    #             dictionnaire_smile,
    #         )

    #st.write(':orange[Le SMILE choisie est :] ')
    #cle = next((k for k, v in dictionnaire_smile.items() if v == option_smile), None)
    # smile_input = dictionnaire_smile.get(option_smile)
    # st.badge(smile_input, icon=":material/check:", color="green")

    option_recepteur = st.selectbox(
        "Choisissez sur quel récepteur vous voulez tester ",
        recepteur,
    )

    #st.write(':orange[La recepteur choisie est :] ')
    st.badge(option_recepteur, icon=":material/check:", color="green")

    option_std_type = st.selectbox(
            "Choisissez sur quel type d'activité vous voulez tester ",
            std_type,
        )
    #st.write(":orange[Le type d'experience choisie est :] ")
    st.badge(option_std_type, icon=":material/check:", color="green")

    if st.button('Prédiction'):
        # print is visible in the server output, not in the page
        #print('button clicked!')
        #st.write('Vous avez fait une prediction 🎉')

        url = st.secrets["URL"]
        params = {
            "smile" : smile_input,
            "recepteur" : option_recepteur,
            "std_type" : option_std_type
        }
        response = requests.get(f"{url}/prediction", params=params)
        data = response.json()

        prediction = data["pchembl_predit"]
        #st.badge(f"{prediction:2f}", icon=":material/check:", color="green")

    # else:
    #     st.write('I was not clicked 😞')


with col2:

    #st.text("Visualisation 3D de la molécule :")

    # 1. Generation de la molecule (Ligand) avec RDKit
    mol = Chem.MolFromSmiles(smile_input)

    if mol is not None:
        mol = Chem.AddHs(mol)
        params = AllChem.ETKDGv3()
        params.randomSeed = 42

        if AllChem.EmbedMolecule(mol, params)== 0:
            AllChem.MMFFOptimizeMolecule(mol)
            # Conversion en format texte pour py3Dmol
            mol_block = Chem.MolToMolBlock(mol)

            #Creation de la vue py3Dmol
            view = py3Dmol.view(width=300, height=150)
            # Le modele 1 sera la molecule (puisqu'elle est ajoutee en second)
            view.addModel(mol_block, 'mol')

            # Style pour la molecule : betonnets et spheres bien visibles
            view.setStyle({'stick': {'colorscheme': 'cyanCarbon', 'radius': 0.2},
                                        'sphere': {'colorscheme': 'cyanCarbon', 'scale': 0.3}})

            # Centrer et zoomer
            view.zoomTo()
            view.setBackgroundColor('#111111') # Fond sombre pour faire ressortir les couleurs (optionnel)



            # 4. Affichage dans Streamlit
            showmol(view, height=150, width=300)


        else:
            st.error("Impossible de générer la structure 3D pour cette molécule")


        # --- LOGIQUE COULEUR & TEXTE ---
        if prediction!= None :
            if prediction >= 7.5:
                texte_qualite = "Affinité forte"
                couleur = "#2e8b57"  # Vert foncé
                couleur_fond = "#a9dfbf"  # Vert clair
            elif prediction >= 6:
                texte_qualite = "Affinité moyenne "
                couleur = "#e67e22"  # Orange
                couleur_fond = "#fad7a0"  # Orange clair
            else:
                texte_qualite = "Affinité faible"
                couleur = "#c0392b"  # Rouge
                couleur_fond = "#f5b7b1"  # Rouge clair

            # --- CRÉATION DU GRAPHIQUE ---

            fig = go.Figure(
                go.Indicator(
                    mode="gauge+number",
                    value=prediction,
                    number={"suffix": " pChEMBL", "font": {"size": 15}},
                    gauge={
                        "axis": {"range":[2,11], "tickwidth": 1},
                        "bar": {"color": couleur},
                        "borderwidth": 1,
                        "bordercolor": "lightgray",
                        "steps": [{"range":[2,11], "color": couleur_fond}],
                    },
                )
            )

            fig.update_layout(
                height=200,
                margin=dict(l=30, r=30, t=50, b=10),
                paper_bgcolor="rgba(0,0,0,0)",
                font={"family": "Arial"},
            )

            # --- AFFICHAGE DANS STREAMLIT ---
            st.markdown(
                f"<h5 style='text-align: center; color: {couleur}; margin-bottom: -20px;'>{texte_qualite}</h5>",
                unsafe_allow_html=True,
            )
            st.plotly_chart(fig, width="stretch")


    else:
        st.error('Le Smile entre est invalide')
