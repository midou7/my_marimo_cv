import marimo

__generated_with = "0.26.1"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import textwrap

    return mo, textwrap


@app.cell
def _(mo, textwrap):
    header = mo.hstack(
        [
            mo.md(
                textwrap.dedent(
                    """
                    # Mehdi Rouan-Serik
                    **Enseignant-Chercheur Contractuel · Optimisation Combinatoire, Recherche Opérationnelle & IA**

                    BO-A-RC 15, INSA Rouen Normandie, Saint-Étienne-du-Rouvray 76800, France · Né le 06 Octobre 1986
                    """
                ).strip()
            ),
            mo.md(
                textwrap.dedent(
                    """
                    **Contact**
                    - **Email :** [mehdi.rouan-serik@insa-rouen.fr](mailto:mehdi.rouan-serik@insa-rouen.fr)
                    - **Téléphone :** +33 759 012 421 / +33 02 32 95 98 56
                    - **LinkedIn :** [linkedin.com/in/mehdi-rouan-serik-99772763](https://www.linkedin.com/in/mehdi-rouan-serik-99772763/)
                    """
                ).strip()
            ),
        ],
        justify="space-between",
        align="start",
        widths=[0.68, 0.32],
        gap="1.5rem",
    )

    quick_stats = mo.hstack(
        [
            mo.stat(label="Expérience", value="16+ ans", caption="Académique & ingénierie (depuis 2010)"),
            mo.stat(label="Poste actuel", value="INSA Rouen", caption="ISIA · LITIS (depuis sept. 2025)"),
            mo.stat(label="Publications", value="7", caption="Revues, conférences & préprint"),
            mo.stat(label="Langues", value="FR C2 · EN C1", caption="Arabe (langue maternelle)"),
        ],
        widths="equal",
        gap="1rem",
    )
    return header, quick_stats


@app.cell
def _(mo, textwrap):
    experience_view = mo.md(
        textwrap.dedent(
            """
            ### Enseignant chercheur contractuel
            **INSA Rouen Normandie — ISIA — LITIS** *(Saint-Étienne-du-Rouvray, France)* · **Septembre 2025 – Aujourd'hui**

            - **Analyse numérique** pour ITI3 *(TD & TDM)*.
            - **Traitement de signal** pour ITI3 *(TDM)*.
            - **Théorie de l'information** pour ITI4 *(TDM)*.
            - **Statistique** pour ITI3.
            - **Optimisation** pour ITI3.
            - **Projets d'intégration** pour ITI3.
            - **Encadrement de stages :** Stage de spécialité *(4ème année)* & Stage d'ingénieurs *(5ème année)*.
            - **Outils mathématiques pour le machine learning (OM2L)** & **Introduction au machine learning (IML)** pour TIIA.

            ---

            ### Maître de conférences
            **Institut de Maintenance et de Sécurité Industrielle (IMSI), Université d'Oran 2 Mohamed Ben Ahmed** *(Oran, Algérie)* · **Septembre 2014 – Août 2025**

            #### Cours, TD & TP
            - **Mathématiques 3 & 5** pour étudiants en L2 & M1.
            - **Algorithmique** pour étudiants en L1.
            - **Bureautique & Technologies Web** *(Cours, TP)* pour étudiants en L1.
            - **Méthodes numériques** pour étudiants en M1.
            - **Algorithmique & programmation** pour étudiants en M1.
            - **Informatique 3** pour étudiants en L2.
            - **Techniques d'optimisation** pour étudiants en M2.
            - **Recherche opérationnelle** pour étudiants en L2.
            - **Systèmes d'information** pour étudiants en M1.
            - **Programmation informatique appliquée aux Sciences et Technologies** pour étudiants en M1.

            ---

            ### Enseignant vacataire
            **École polytechnique d'Oran — Maurice Audin** *(Oran, Algérie)* · **Octobre 2012 – Mars 2018**

            #### Cours, TD & TP
            - **TP Informatique** pour étudiants en L1 *(Université Oran 1)*.
            - **Théorie des langages** pour les L2.
            - **Logique** pour étudiants en L3.
            - **Mathématiques appliquées aux réseaux** pour les L1 & L2 *(INSIM)*.

            ---

            ### Ingénieur en Informatique
            **Service technique de la commune de Sidi Chami** *(Algérie)* · **Juin 2010 – Septembre 2014**

            - **Maintenance** des logiciels et du matériel informatique.
            - **Développement** de logiciels de gestion technique et financière.
            """
        ).strip()
    )

    education_view = mo.md(
        textwrap.dedent(
            """
            ### Thèse de Doctorat en Informatique
            **Université Oran 1 Ahmed Ben Bella** *(Oran, Algérie)* · **2012 – 2018**

            - **Intitulé :** *Application de métaheuristiques hybrides pour l'optimisation multiobjectif dans les réseaux de capteurs sans-fil.*
            - **Modélisation mathématique :** Proposition d'un modèle en programmation linéaire en nombres entiers (**PLNE**) pour le déploiement de caméras.
            - **Résolution exacte :** Résolution d'instances de petite taille avec le solveur **IBM CPLEX**.
            - **Approches approchées :** Proposition d'heuristiques (*Greedy Search*) et de métaheuristiques (**GA**, **SA** & **PSO**) accompagnées d'une étude comparative.

            ---

            ### Thèse de Magistère en Informatique
            **Université Oran 1 Ahmed Ben Bella** *(Oran, Algérie)* · **2009 – 2012**

            - **Intitulé :** *Implémentation de métaheuristiques hybrides sur accélérateurs graphiques GPU.*
            - **Architectures parallèles :** Implémentation de métaheuristiques hybrides sur architectures multi-cœurs et GPU.
            - **Benchmarking :** Implémentation de plusieurs recherches locales sur différentes plateformes d'exécution (**CPU**, **Threading**, **GPU**) et études comparatives.

            ---

            ### Mémoire d'Ingénieur d'État en Informatique
            **Université Oran 1 Ahmed Ben Bella** *(Oran, Algérie)* · **2004 – 2009**

            - **Intitulé :** *Développement d'un système d'authentification pour les réseaux MANET.*
            - **Protocole de sécurité :** Extension du protocole de routage des réseaux ad-hoc **SAODV** par un système d'authentification à base de clé publique **SAKM**.
            """
        ).strip()
    )

    teaching_view = mo.md(
        textwrap.dedent(
            """
            ### INSA Rouen Normandie *(depuis Septembre 2025)*

            - **Analyse numérique (ITI3) :** TD & TDM *(36 h)*.
            - **Traitement de signal (ITI3) :** TDM *(36 h)*.
            - **Projets d'Intégration (ITI3) :** TD & TDM *(36 h)*.
            - **Statistiques (ITI3) :** TD & TDM *(36 h)*.
            - **Optimisation (ITI3) :** TD & TDM *(18 h)*.
            - **Théorie de l'information (ITI4) :** TDM.
            - **Stages ingénieurs (ITI4–5) :** Suivi de stage *(8 h)*, Stage de spécialité *(4ème année)* & Stage d'ingénieurs *(5ème année)*.
            - **Formation en alternance (TIIA / TIIA3) :** Montage et préparation des cours, montage de la formation en alternance, préparation des cours **OM2L** & **IML**.

            ---

            ### Université d'Oran 2 — IMSI *(2014 – 2025)*

            - **Mathématiques 3 & 5 :** TD & TP, L2 & M1, *90 h/an* *(2014 – 2016)*.
            - **Algorithmique :** Cours, TD & TP *(en Français & en Anglais)*, L1, *90 h/an* *(2014 – 2025)* · **Support de cours :** *Informatique 1* (IMSI, 2018) · **Cours en ligne :** [Bureautique & Technologie Web](https://elearn.univ-oran2.dz/course/view.php?id=4288).
            - **Bureautique & Technologies Web :** Cours & TP, L1 & M1, *90 h/an* *(2015 – 2017)*.
            - **Méthodes numériques :** Cours, TD & TP, M1, *90 h/an* *(2015 – 2017)*.
            - **Algorithmique & Programmation :** Cours, TD & TP, M1, *90 h/an* *(2015 – 2018)* · **Cours en ligne :** [Algorithmique & Programmation](https://elearn.univ-oran2.dz/course/view.php?id=554).
            - **Informatique 3 :** TD & TP, L2, *90 h/an* *(2018)*.
            - **Systèmes d'Information :** Cours, TD & TP, M1, *90 h/an* *(2021)*.
            - **Techniques d'optimisation :** Cours, TD & TP, M2, *90 h/an* *(2016 – 2025)* · **Support de cours :** *Techniques d'optimisation* (IMSI, 2023) · **Cours en ligne :** [Techniques d'optimisation](https://elearn.univ-oran2.dz/course/view.php?id=546).
            - **Programmation Informatique pour ST :** Cours, TD & TP, M1, *90 h/an*.
            """
        ).strip()
    )

    supervision_view = mo.md(
        textwrap.dedent(
            """
            ### Encadrement de thèses et projets *(Projets L3, Projets M2)*

            #### 2024
            - **Artificial Intelligence Technics for the Unicost Set Cover Problem** — *Université d'Oran 2, Juillet 2024*.
            - **Réalisation d'un robot nettoyeur** — *Université d'Oran 2, Juillet 2024*.
            - **Classification d'accident au travail à l'aide de techniques d'apprentissage automatique** — *Université d'Oran 2, Juillet 2024*.

            #### 2023
            - **Gestion de la maintenance assistée par ordinateur pour un établissement hospitalier** — *Université d'Oran 2, Juillet 2023*.
            - **Réalisation d'un robot mobile autonome** — *Université d'Oran 2, Juillet 2023*.
            - **Conception d'un parking intelligent** — *Université d'Oran 2, Juillet 2023*.

            #### 2022
            - **Réalisation d'une application décentralisée basée sur blockchain pour la gestion de la santé** — *Université Oran 1, Juillet 2022*.
            - **Classification des images médicales à l'aide des techniques d'intelligence artificielle (Cancers pulmonaires)** — *Université d'Oran 2, Juillet 2022*.

            #### 2021
            - **Simulation et réalisation d'un système de gestion des feux tricolores à l'aide d'automate programmable industriel (Smart City)** — *Université d'Oran 2, Juillet 2021*.
            - **Réalisation d'une application pour le tramway d'Oran** — *Université Oran 1, Juin 2021*.
            - **Réalisation d'une application mobile pour les jeux méditerranéens d'Oran** — *Université Oran 1, Juin 2021*.

            #### 2020
            - **Application de la technologie blockchain pour la traçabilité des médicaments** — *Université Oran 1, Octobre 2020*.
            - **Simulation d'un système d'authentification à l'aide de tag RFID** — *Université d'Oran 2, Octobre 2020*.
            - **Gestion de la maintenance assistée par ordinateur (Machine Learning pour la maintenance prédictive)** — *Université d'Oran 2, Juillet 2020*.

            #### 2019
            - **Études comparatives pour la sécurité dans les transactions médicales : Cas d'étude d'un cabinet médical** — *Université Oran 1, Juin 2019*.
            """
        ).strip()
    )

    research_view = mo.md(
        textwrap.dedent(
            """
            ### Publications & Communications

            - **Mai 2025 :** *Classification Layers and Pooling Strategies for Generalization in Plant Disease Identification*, SSRN preprint.
            - **Décembre 2024 :** *Artificial Intelligence Technics for the Unicost Set Covering Problem*, Symposium National sur les Mathématiques Innovantes : Rétrospective et Perspectives (**SNMPI'24**), Université de Mostaganem.
            - **Novembre 2022 :** *Adaptive Particle Swarm Optimization of Cost Deployment in Visual Sensor Networks*, in *2022 3rd International Conference on Embedded & Distributed Systems (EDIS)*, pp. 96–101, **IEEE**.
            - **Juillet 2021 :** **2ème et 3ème place** au *GECCO 2021 Competition on the Optimal Camera Placement Problem (OCP) and the Unicost Set Covering Problem (USCP)*, Université de Haute-Alsace, IRIMAS UR 7499, Mulhouse, France.
            - **Janvier 2018 :** *On optimizing the deployment cost of visual sensor networks*, *Journal of High Speed Networks*, 24(1), 17–30.
            - **Mai 2015 :** *Optimizing Deployment Cost in Camera-Based Wireless Sensor Networks*, *Computer Science and Its Applications — 5th IFIP TC 5 International Conference (CIIA 2015)*, Saïda, Algérie, Springer International Publishing, pp. 454–464.
            - **Septembre 2014 :** *Modélisation du coût de déploiement dans les réseaux de capteurs sans fils*, Journées doctorales **JDLAPECI 2014**.

            ---

            ### Manifestations scientifiques

            - **Membre du comité scientifique :** IMSI, Université d'Oran 2 *(Janvier 2022 – Août 2025)*.
            - **Membre du comité scientifique :** *Symposium National sur les Mathématiques Innovantes : Rétrospective et Perspectives (SNMPI'24)*, Université de Mostaganem *(Décembre 2024)*.
            - **Membre du comité scientifique :** *1ère conférence nationale sur l'ingénierie de la production et la maintenance industrielle (CNIPMI'23)*, LGPMI, Université d'Oran 2 *(Décembre 2023)*.
            - **Membre du comité scientifique :** *Conférence internationale sur les sciences appliquées et l'ingénierie*, Laboratoire du Génie Électrique et des Matériaux, ESGEE Oran *(14–15 Décembre 2022)*.
            - **Membre du comité scientifique :** *National Study Days on Research on Computer Sciences (JERI'2020)*, Dépt. d'informatique, Laboratoire GeCoDe, Université de Saïda *(2020)*.
            - **Membre du comité d'organisation :** *Séminaire national sur la sécurité et le développement durable*, LISIDD, Université d'Oran 2 *(04–05 Décembre 2019)*.
            - **Membre du comité d'organisation :** *Colloque sur l'Optimisation et les Systèmes d'Information (COSI'2015)*, LITIO, Université Oran 1 *(01–03 Juin 2015)*.

            ---

            ### Formations dispensées

            - **30 Mai – 1er Juin 2016 :** *Comment écrire un article scientifique avec LaTeX*, Campus Numérique Francophone, Université Oran 1.
            - **23 – 24 Novembre 2016 :** *Utilisation d'EndNote pour la bibliographie*, Tuteurs universitaires, Université d'Oran 2.
            - **30 Septembre 2016 :** *Introduction à EndNote*, Doctorants en sciences commerciales, Université d'Oran 2.
            """
        ).strip()
    )

    skills_view = mo.md(
        textwrap.dedent(
            """
            ### Compétences Informatiques

            - **Optimisation & Solveurs :** CPLEX, Gurobi & Python-MIP.
            - **Langages avancés :** Python, C/C++, Dart, Matlab, Java, Bash.
            - **Rédaction & Bureautique avancée :** LaTeX, Microsoft Office, Visual Basic for Applications (VBA).
            - **Systèmes d'exploitation avancés :** GNU/Linux, Windows, macOS.
            - **Calcul haute performance (HPC) :** Exécution sur serveurs distants via **Slurm**.
            - **Calcul parallèle :** MPI, OpenMP, CUDA.
            - **Développement Web & Mobile :** HTML5/CSS, JavaScript, Django, Flutter, React.
            - **Outils collaboratifs :** GitHub, Overleaf.

            ---

            ### Compétences Numériques *(Grille d'autoévaluation Europass)*

            | Traitement de l'information | Communication | Création de contenu | Sécurité | Résolution de problèmes |
            | :--- | :--- | :--- | :--- | :--- |
            | **Utilisateur expérimenté** | **Utilisateur expérimenté** | **Utilisateur expérimenté** | **Utilisateur indépendant** | **Utilisateur expérimenté** |

            ---

            ### Compétences Linguistiques *(CECRL)*

            - **Langue maternelle :** Arabe.
            - **Français :** **C2** *(Comprendre : Écouter C2, Lire C2 · Parler : Conversation C2, Oral en continu C2 · Écrire : C2)*.
            - **Anglais :** **C1** *(Comprendre : Écouter C1, Lire C1 · Parler : Conversation C1, Oral en continu C1 · Écrire : C1)*.

            ---

            ### Loisirs & Centres d'intérêt

            - **Sports :** Apprécie tous les types de sport, spécialement le football.
            - **Culture & Découverte :** Voyages et rencontres culturelles.
            - **Passions :** Astronomie & prestidigitation.
            """
        ).strip()
    )
    return (
        education_view,
        experience_view,
        research_view,
        skills_view,
        supervision_view,
        teaching_view,
    )


@app.cell
def _(
    education_view,
    experience_view,
    header,
    mo,
    quick_stats,
    research_view,
    skills_view,
    supervision_view,
    teaching_view,
):
    tabs = mo.ui.tabs(
        {
            "Expériences": experience_view,
            "Éducation": education_view,
            "Enseignements": teaching_view,
            "Encadrements": supervision_view,
            "Recherche & Comités": research_view,
            "Compétences & Langues": skills_view,
        }
    )

    mo.vstack([header, quick_stats, mo.md("---"), tabs], gap="1rem")


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
