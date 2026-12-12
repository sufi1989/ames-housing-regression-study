# Analysis Context

This is the canonical project context record for the Ames Housing study.
It contains the complete documented project, dataset, analysis, result, and provenance information.

The record is maintained as Markdown so it can be read directly by people and language models.

## project

- **project_name:** Ames Housing Project
- **dataset_name:** Ames Housing Dataset
- **project_context:** The dataset describes residential homes in Ames, Iowa, USA. The dataset description states that it is commonly used for housing-price regression and predictive analytics. The current project stage is documentation and initial dataset understanding from the existing loading notebook; no modeling, feature engineering, splitting, transformation, or relationship analysis is established.
- **project_purpose:** Document the dataset context and schema and build a reliable foundation for supervised regression aimed at predicting house sale prices. The current stage records loading and univariate understanding; modeling, feature engineering, splitting, transformation, and relationship analysis remain future stages.

### provenance


#### Entry 1

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** Describes Ames residential-property data, its 2,930 observations and 79 features, SalePrice, mixed numerical and categorical features, and common regression use.

#### Entry 2

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** 01 â€” Load Data
- **evidence:** Notebook markdown states that this stage inspects dimensions, variables, dtypes, missingness, duplicate rows, and cardinality and does not perform modeling or broader analysis.

#### Entry 3

- **source_file:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt
- **source_type:** authoritative_external_data_dictionary
- **section:** DESCRIPTIVE ABSTRACT; VARIABLE DESCRIPTIONS
- **evidence:** Documents the Ames Assessor's Office source, 2,930 observations, 82 variables, measurement classes, and per-variable meanings.

## problem_definition

- **problem_type:** supervised_regression
- **analysis_lens:** All subsequent analysis should be evaluated through the lens of predicting continuous house sale prices from documented property attributes.
- **target_variable:** SalePrice
- **target_definition:** SalePrice is the continuous response representing the sale price of a house, measured in dollars according to the authoritative data dictionary.
- **positive_class:** Not recorded
- **analytical_question:** How can the documented property attributes be understood and prepared to predict continuous house sale prices in Ames, Iowa?
- **prediction_objective:** Develop and evaluate a future supervised regression model that predicts SalePrice from documented predictor-candidate property attributes. Order and PID are identifiers and are excluded from the predictor scope unless explicitly justified later.

### provenance


#### Entry 1

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** Identifies SalePrice as representing sale price and describes regression tasks, including predicting housing prices.

#### Entry 2

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** 01 â€” Load Data
- **evidence:** States that the response variable is identified for later analysis and that no modeling is performed.

#### Entry 3

- **source_file:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt
- **source_type:** authoritative_external_data_dictionary
- **section:** VARIABLE DESCRIPTIONS
- **evidence:** Defines SalePrice as continuous sale price in dollars and identifies the dataset's regression-project context.

## dataset

- **dataset_name:** Ames Housing Dataset
- **source_provenance:** The local CSV path is shown by the loading notebook; the dataset description documents the Ames, Iowa residential-housing context and common use. Variable definitions and measurement classes are documented by the external De Cock data dictionary.
- **source_description:** Residential-property observations from Ames, Iowa, USA, with housing attributes and a documented SalePrice field. The description reports 2,930 instances and 79 features; the loaded file contains 82 columns, which includes the response and additional fields present in the local CSV.
- **local_file_path:** C:\Users\suff-\Desktop\Housing Data\Data\AmesHousing.csv
- **rows:** 2930
- **columns:** 82
- **loading_method:** pandas.read_csv(DATA_PATH, na_values=["NA"])
- **dataframe_name:** df

### missing_values_description

- **documented:** The dataset description does not report missing-value counts.
- **observed:** The notebook calculated df.isna().sum() after parsing literal NA as missing and reported the counts and percentages below. This does not establish that other unrecognized missing-value representations were detected.
- **percentage_denominator:** 2930
- **parsing_configuration:** Only the literal string NA is explicitly supplied through na_values=["NA"].

### schema_evidence

- **documented_variable_meanings:** The schema entries now contain the authoritative per-variable descriptions, roles, measurement classes, documented ordinal orders, and observed categorical values from the loaded CSV.
- **observed_attributes:** The notebook's saved column, dtype, missingness, and cardinality outputs support the schema entries. Cardinality uses df.nunique(dropna=False), so missing values are included in unique_count. No per-variable descriptive statistics were calculated.
- **type_consistency:** Each schema data_type is the documented conceptual family: nominal/ordinal are categorical and discrete/continuous are numeric. The prior storage-derived type is retained in each type_consistency.previous_schema_data_type field.
- **observed_values:** For every categorical schema entry, observed_values contains the actual unique values from Data/AmesHousing.csv, including null for parsed missing values where present.

### schema


#### Entry 1

- **name:** Order
- **role:** identifier
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 2930
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Observation number.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 2

- **name:** PID
- **role:** identifier
- **data_type:** categorical
- **storage_dtype:** int64
- **measurement_type:** nominal
- **unique_count:** 2930
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Parcel identification number; can be used with the city website for parcel review.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 3

- **name:** MS SubClass
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** int64
- **measurement_type:** nominal
- **unique_count:** 16
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Identifies the type of dwelling involved in the sale.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- 20
- 60
- 120
- 50
- 85
- 160
- 80
- 30
- 90
- 190
- 45
- 70
- 75
- 40
- 180
- 150

#### Entry 4

- **name:** MS Zoning
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 7
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** General zoning classification of the sale.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- RL
- RH
- FV
- RM
- C (all)
- I (all)
- A (agr)

#### Entry 5

- **name:** Lot Frontage
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 129
- **non_null_count:** 2440
- **missing_count:** 490
- **missing_percentage:** 16.723549
- **description:** Linear feet of street connected to the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 6

- **name:** Lot Area
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 1960
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Lot size in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 7

- **name:** Street
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 2
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of road access to the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Pave
- Grvl

#### Entry 8

- **name:** Alley
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 3
- **non_null_count:** 198
- **missing_count:** 2732
- **missing_percentage:** 93.242321
- **description:** Type of alley access to the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Not recorded
- Pave
- Grvl

#### Entry 9

- **name:** Lot Shape
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 4
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** General shape of the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- IR3
- IR2
- IR1
- Reg

##### observed_values

- IR1
- Reg
- IR2
- IR3

#### Entry 10

- **name:** Land Contour
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 4
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Flatness or terrain contour of the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Lvl
- HLS
- Bnk
- Low

#### Entry 11

- **name:** Utilities
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 3
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of utilities available.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- ELO
- NoSeWa
- NoSewr
- AllPub

##### observed_values

- AllPub
- NoSewr
- NoSeWa

#### Entry 12

- **name:** Lot Config
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Lot configuration.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Corner
- Inside
- CulDSac
- FR2
- FR3

#### Entry 13

- **name:** Land Slope
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 3
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Slope of the property.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Gtl
- Mod
- Sev

##### observed_values

- Gtl
- Mod
- Sev

#### Entry 14

- **name:** Neighborhood
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 28
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Physical location within Ames city limits.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- NAmes
- Gilbert
- StoneBr
- NWAmes
- Somerst
- BrDale
- NPkVill
- NridgHt
- Blmngtn
- NoRidge
- SawyerW
- Sawyer
- Greens
- BrkSide
- OldTown
- IDOTRR
- ClearCr
- SWISU
- Edwards
- CollgCr
- Crawfor
- Blueste
- Mitchel
- Timber
- MeadowV
- Veenker
- GrnHill
- Landmrk

#### Entry 15

- **name:** Condition 1
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 9
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Proximity to various conditions.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Norm
- Feedr
- PosN
- RRNe
- RRAe
- Artery
- PosA
- RRAn
- RRNn

#### Entry 16

- **name:** Condition 2
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 8
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Proximity to various conditions when more than one is present.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Norm
- Feedr
- PosA
- PosN
- Artery
- RRNn
- RRAe
- RRAn

#### Entry 17

- **name:** Bldg Type
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of dwelling.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- 1Fam
- TwnhsE
- Twnhs
- Duplex
- 2fmCon

#### Entry 18

- **name:** House Style
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 8
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Style of dwelling.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- 1Story
- 2Story
- 1.5Fin
- SFoyer
- SLvl
- 2.5Unf
- 1.5Unf
- 2.5Fin

#### Entry 19

- **name:** Overall Qual
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** int64
- **measurement_type:** ordinal
- **unique_count:** 10
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Rates the overall material and finish of the house, from very poor to very excellent.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10

##### observed_values

- 6
- 5
- 7
- 8
- 9
- 4
- 3
- 2
- 10
- 1

#### Entry 20

- **name:** Overall Cond
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** int64
- **measurement_type:** ordinal
- **unique_count:** 9
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Rates the overall condition of the house, from very poor to very excellent.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10

##### observed_values

- 5
- 6
- 7
- 2
- 8
- 4
- 9
- 3
- 1

#### Entry 21

- **name:** Year Built
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 118
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Original construction date.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 22

- **name:** Year Remod/Add
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 61
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Remodel date; same as construction date if there were no remodeling or additions.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 23

- **name:** Roof Style
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 6
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of roof.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Hip
- Gable
- Mansard
- Gambrel
- Shed
- Flat

#### Entry 24

- **name:** Roof Matl
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 8
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Roof material.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- CompShg
- WdShake
- Tar&Grv
- WdShngl
- Membran
- ClyTile
- Roll
- Metal

#### Entry 25

- **name:** Exterior 1st
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 16
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Primary exterior covering on the house.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- BrkFace
- VinylSd
- Wd Sdng
- CemntBd
- HdBoard
- Plywood
- MetalSd
- AsbShng
- WdShing
- Stucco
- AsphShn
- BrkComm
- CBlock
- PreCast
- Stone
- ImStucc

#### Entry 26

- **name:** Exterior 2nd
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 17
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Secondary exterior covering on the house, if more than one material is used.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Plywood
- VinylSd
- Wd Sdng
- BrkFace
- CmentBd
- HdBoard
- Wd Shng
- MetalSd
- ImStucc
- Brk Cmn
- AsbShng
- Stucco
- AsphShn
- CBlock
- Stone
- PreCast
- Other

#### Entry 27

- **name:** Mas Vnr Type
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 5
- **non_null_count:** 1155
- **missing_count:** 1775
- **missing_percentage:** 60.580205
- **description:** Masonry veneer type.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Stone
- Not recorded
- BrkFace
- BrkCmn
- CBlock

#### Entry 28

- **name:** Mas Vnr Area
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 446
- **non_null_count:** 2907
- **missing_count:** 23
- **missing_percentage:** 0.784983
- **description:** Masonry veneer area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 29

- **name:** Exter Qual
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 4
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Evaluates the quality of the exterior material.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Gd
- Ex
- Fa

#### Entry 30

- **name:** Exter Cond
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Evaluates the present condition of the exterior material.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Gd
- Fa
- Po
- Ex

#### Entry 31

- **name:** Foundation
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 6
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of foundation.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- CBlock
- PConc
- Wood
- BrkTil
- Slab
- Stone

#### Entry 32

- **name:** Bsmt Qual
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **description:** Evaluates basement height; includes a no-basement level.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Gd
- Ex
- Not recorded
- Fa
- Po

#### Entry 33

- **name:** Bsmt Cond
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **description:** Evaluates the general condition of the basement.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- Gd
- TA
- Not recorded
- Po
- Fa
- Ex

#### Entry 34

- **name:** Bsmt Exposure
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 2847
- **missing_count:** 83
- **missing_percentage:** 2.832765
- **description:** Refers to walkout or garden-level wall exposure.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- No
- Mn
- Av
- Gd

##### observed_values

- Gd
- No
- Mn
- Av
- Not recorded

#### Entry 35

- **name:** BsmtFin Type 1
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 7
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **description:** Rating of the first basement finished area.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ

##### observed_values

- BLQ
- Rec
- ALQ
- GLQ
- Unf
- LwQ
- Not recorded

#### Entry 36

- **name:** BsmtFin SF 1
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 996
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Type 1 finished basement square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 37

- **name:** BsmtFin Type 2
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 7
- **non_null_count:** 2849
- **missing_count:** 81
- **missing_percentage:** 2.764505
- **description:** Rating of the second basement finished area when multiple types are present.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ

##### observed_values

- Unf
- LwQ
- BLQ
- Rec
- Not recorded
- GLQ
- ALQ

#### Entry 38

- **name:** BsmtFin SF 2
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 275
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Type 2 finished basement square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 39

- **name:** Bsmt Unf SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 1138
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Unfinished basement area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 40

- **name:** Total Bsmt SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 1059
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Total basement area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 41

- **name:** Heating
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 6
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of heating.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- GasA
- GasW
- Grav
- Wall
- Floor
- OthW

#### Entry 42

- **name:** Heating QC
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Heating quality and condition.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- Fa
- TA
- Ex
- Gd
- Po

#### Entry 43

- **name:** Central Air
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 2
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Central air conditioning availability.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Y
- N

#### Entry 44

- **name:** Electrical
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Electrical system classification.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- FuseP
- FuseF
- FuseA
- Mix
- SBrkr

##### observed_values

- SBrkr
- FuseA
- FuseF
- FuseP
- Not recorded
- Mix

#### Entry 45

- **name:** 1st Flr SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 1083
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** First-floor area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 46

- **name:** 2nd Flr SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 635
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Second-floor area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 47

- **name:** Low Qual Fin SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 36
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Low-quality finished area across all floors in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 48

- **name:** Gr Liv Area
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 1292
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Above-grade ground-level living area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 49

- **name:** Bsmt Full Bath
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** discrete
- **unique_count:** 5
- **non_null_count:** 2928
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **description:** Number of full bathrooms in the basement.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 50

- **name:** Bsmt Half Bath
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** discrete
- **unique_count:** 4
- **non_null_count:** 2928
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **description:** Number of half bathrooms in the basement.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 51

- **name:** Full Bath
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Number of full bathrooms above grade.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 52

- **name:** Half Bath
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 3
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Number of half bathrooms above grade.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 53

- **name:** Bedroom AbvGr
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 8
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Number of bedrooms above grade; basement bedrooms are not included.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 54

- **name:** Kitchen AbvGr
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 4
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Number of kitchens above grade.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 55

- **name:** Kitchen Qual
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Kitchen quality.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Gd
- Ex
- Fa
- Po

#### Entry 56

- **name:** TotRms AbvGrd
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 14
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Total rooms above grade; bathrooms are not included.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 57

- **name:** Functional
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 8
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Home functionality, assuming typical functionality unless deductions are warranted.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Sal
- Sev
- Maj2
- Maj1
- Mod
- Min2
- Min1
- Typ

##### observed_values

- Typ
- Mod
- Min1
- Min2
- Maj1
- Maj2
- Sev
- Sal

#### Entry 58

- **name:** Fireplaces
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Number of fireplaces.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 59

- **name:** Fireplace Qu
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 1508
- **missing_count:** 1422
- **missing_percentage:** 48.532423
- **description:** Fireplace quality; includes no fireplace.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- Gd
- Not recorded
- TA
- Po
- Ex
- Fa

#### Entry 60

- **name:** Garage Type
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 7
- **non_null_count:** 2773
- **missing_count:** 157
- **missing_percentage:** 5.358362
- **description:** Garage location.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Attchd
- BuiltIn
- Basment
- Detchd
- Not recorded
- CarPort
- 2Types

#### Entry 61

- **name:** Garage Yr Blt
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** discrete
- **unique_count:** 104
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **description:** Year the garage was built.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 62

- **name:** Garage Finish
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 4
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **description:** Interior finish of the garage; includes no garage.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Unf
- RFn
- Fin

##### observed_values

- Fin
- Unf
- RFn
- Not recorded

#### Entry 63

- **name:** Garage Cars
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** discrete
- **unique_count:** 7
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Garage size in car capacity.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 64

- **name:** Garage Area
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** float64
- **measurement_type:** continuous
- **unique_count:** 604
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **description:** Garage size in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 65

- **name:** Garage Qual
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **description:** Garage quality; includes no garage.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Not recorded
- Fa
- Gd
- Ex
- Po

#### Entry 66

- **name:** Garage Cond
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 6
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **description:** Garage condition; includes no garage.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_values

- TA
- Not recorded
- Fa
- Gd
- Ex
- Po

#### Entry 67

- **name:** Paved Drive
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 3
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Paved driveway status.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- N
- P
- Y

##### observed_values

- P
- Y
- N

#### Entry 68

- **name:** Wood Deck SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 380
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Wood deck area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 69

- **name:** Open Porch SF
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 252
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Open porch area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 70

- **name:** Enclosed Porch
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 183
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Enclosed porch area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 71

- **name:** 3Ssn Porch
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 31
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Three-season porch area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 72

- **name:** Screen Porch
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 121
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Screen porch area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 73

- **name:** Pool Area
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 14
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Pool area in square feet.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 74

- **name:** Pool QC
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 13
- **missing_count:** 2917
- **missing_percentage:** 99.556314
- **description:** Pool quality; includes no pool.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- NA
- Fa
- TA
- Gd
- Ex

##### observed_values

- Not recorded
- Ex
- Gd
- TA
- Fa

#### Entry 75

- **name:** Fence
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** ordinal
- **unique_count:** 5
- **non_null_count:** 572
- **missing_count:** 2358
- **missing_percentage:** 80.477816
- **description:** Fence quality; includes no fence.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** ordinal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### documented_order

- NA
- MnWw
- GdWo
- MnPrv
- GdPrv

##### observed_values

- Not recorded
- MnPrv
- GdPrv
- GdWo
- MnWw

#### Entry 76

- **name:** Misc Feature
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 6
- **non_null_count:** 106
- **missing_count:** 2824
- **missing_percentage:** 96.382253
- **description:** Miscellaneous feature not covered in other categories.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Not recorded
- Gar2
- Shed
- Othr
- Elev
- TenC

#### Entry 77

- **name:** Misc Val
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 38
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Dollar value of a miscellaneous feature.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 78

- **name:** Mo Sold
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 12
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Month sold (MM).
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 79

- **name:** Yr Sold
- **role:** predictor_candidate
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** discrete
- **unique_count:** 5
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Year sold (YYYY).
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** discrete
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

#### Entry 80

- **name:** Sale Type
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 10
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Type of sale.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- WD
- New
- COD
- ConLI
- Con
- ConLD
- Oth
- ConLw
- CWD
- VWD

#### Entry 81

- **name:** Sale Condition
- **role:** predictor_candidate
- **data_type:** categorical
- **storage_dtype:** str
- **measurement_type:** nominal
- **unique_count:** 6
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Condition of sale.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** categorical
- **documented_type:** nominal
- **mapped_conceptual_data_type:** categorical
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

##### observed_values

- Normal
- Partial
- Family
- Abnorml
- Alloca
- AdjLand

#### Entry 82

- **name:** SalePrice
- **role:** target
- **data_type:** numeric
- **storage_dtype:** int64
- **measurement_type:** continuous
- **unique_count:** 1032
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **description:** Sale price in dollars.
- **documentation_source:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt

##### type_consistency

- **previous_schema_data_type:** numeric
- **documented_type:** continuous
- **mapped_conceptual_data_type:** numeric
- **matches_after_mapping:** Yes
- **note:** Nominal/ordinal map to categorical and discrete/continuous map to numeric; storage_dtype remains the observed pandas dtype.

### provenance


#### Entry 1

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Imports and Data Path; Load the Dataset; Dataset Dimensions; Column Names; Pandas Data Types; Missing Values; Cardinality / Unique Values
- **evidence:** Saved outputs establish the local CSV path, df, 2930 x 82 dimensions, exact column names, dtypes, missing counts/percentages, and cardinalities.

#### Entry 2

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** Documents the Ames context, broad numerical/categorical feature mix, 2,930 instances, 79 features, and SalePrice meaning.

## micro_eda


### dataset_structure


#### observations

- The loaded DataFrame has 2,930 observations and 82 variables.
- The schema contains numeric storage dtypes (int64/float64) and string storage dtypes (str).
- Order and PID each have 2,930 unique values, but the permitted sources do not define either as an identifier.

#### interpretations

- The file is a mixed-type tabular housing dataset.
- The 79-feature count in the description differs from the 82 columns observed in the local loaded file; the sources do not explain the difference.
- No conclusion about identifier uniqueness, variable domains, distributions, or data quality beyond completed checks is made.

#### provenance


##### Entry 1

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Dataset Dimensions; Column Names; Pandas Data Types; Cardinality / Unique Values
- **evidence:** Saved outputs show dimensions, names, storage dtypes, and unique counts.

##### Entry 2

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** Documents the broad housing context and 79-feature description.

### target_distribution

- **target:** SalePrice

#### observations

- SalePrice is documented as the sale price and is stored as int64 with 1,032 unique values, 2,930 non-null values, and 0 missing values.
- A target distribution, class counts, proportions, or descriptive statistics were not calculated in the loading notebook.

#### interpretations

- The dataset description supports a continuous price-regression use, but the project prediction objective remains not finalized.

#### provenance


##### Entry 1

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** Defines SalePrice and describes regression use.

##### Entry 2

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Pandas Data Types; Missing Values; Cardinality / Unique Values; 01 â€” Load Data
- **evidence:** Saved outputs show SalePrice dtype, cardinality, and missingness; markdown states no modeling and response identification for later analysis.

### categorical_variables

- **variables:** String-stored variables are recorded as categorical data_type in schema where the dataset's broad mixed-type description supports that interpretation; exact conceptual domains and category frequencies were not established.
- **observed_values:** Not listed: the notebook reports unique-value counts, not the values or frequency distributions.

#### observations

- String-stored columns have storage_dtype str and cardinalities ranging from 2 to 28 among the listed categorical fields.
- The notebook does not calculate category frequencies or balance.

#### interpretations

- The external De Cock dictionary identifies nominal and ordinal fields and supplies documented category meanings/orders where applicable. The current univariate notebook uses those orders for rating-like displays; observed values still require domain validation.

#### provenance


##### Entry 1

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Pandas Data Types; Cardinality / Unique Values
- **evidence:** Saved outputs provide string dtypes and unique counts.

##### Entry 2

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** States that features include categorical variables.

##### Entry 3

- **source_file:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt
- **source_type:** authoritative_external_data_dictionary
- **section:** VARIABLE DESCRIPTIONS
- **evidence:** Defines nominal and ordinal variables and their documented levels/orders.

### numerical_variables

- **variables:** Columns stored as int64 or float64 are recorded as numeric in schema; their conceptual measurement types are not assigned unless established by the sources.

#### observations

- The notebook reports numeric storage dtypes and cardinalities for numeric fields, including SalePrice.
- No means, medians, quantiles, ranges, distribution shapes, outlier checks, or relationships were calculated.

#### interpretations

- The external De Cock dictionary distinguishes documented continuous and discrete measurements. Storage dtype and cardinality alone still do not establish distributions, outliers, or suitability for modeling.

#### provenance


##### Entry 1

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Pandas Data Types; Cardinality / Unique Values
- **evidence:** Saved outputs provide numeric dtypes and unique counts.

##### Entry 2

- **source_file:** Data/About Dataset.txt
- **source_type:** dataset_description
- **section:** About Dataset
- **evidence:** States that the features include numerical variables.

##### Entry 3

- **source_file:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt
- **source_type:** authoritative_external_data_dictionary
- **section:** VARIABLE DESCRIPTIONS
- **evidence:** Defines continuous and discrete measurement classes and variable meanings.

### data_quality_checks


#### checks_performed


##### Entry 1

- **check:** Dataset loading verification
- **result:** Dataset loaded successfully from the displayed local path into DataFrame df.

##### Entry 2

- **check:** Dataset dimensions
- **result:** 2930 rows and 82 columns.

##### Entry 3

- **check:** Column names and schema inspection
- **result:** All 82 column names and their order were displayed; pandas storage dtypes and non-null information were inspected through saved outputs.

##### Entry 4

- **check:** Missing-value counts and percentages
- **result:** df.isna().sum() was calculated and percentages used len(df)=2930. Literal NA was parsed as missing via na_values=["NA"].

##### Entry 5

- **check:** Exact duplicate full rows
- **result:** 0 duplicate rows; 0.00% of rows.

##### Entry 6

- **check:** Unique-value cardinality
- **result:** df.nunique(dropna=False) was calculated for every column, so missing values are included in unique counts.

##### Entry 7

- **check:** Missing-value parsing decision
- **result:** The notebook explicitly treats the literal value NA as a missing value during read_csv; no broader parsing claim is made.
- **results:** Per-column observed dtypes, cardinalities, non-null counts, missing counts, and missing percentages are recorded in dataset.schema.

#### not_assessed

- Validation against documented variable domains or allowed ranges
- Investigation of missingness causes or patterns
- Duplicate analysis beyond exact full-row counting
- Validation of identifier uniqueness or identifier semantics
- Outlier detection
- Distributional or statistical-anomaly assessment
- Relationships between variables
- Formal validation of SalePrice suitability for a project modeling objective
- Potential data leakage
- Modeling assumptions, transformations, splitting, or predictive-model validation
- Per-column descriptive summary statistics or target-distribution statistics

#### provenance


##### Entry 1

- **source_file:** notebooks/01_Load_data.ipynb
- **source_type:** loading_notebook
- **section:** Imports and Data Path; Load the Dataset; Dataset Dimensions; Pandas Data Types; Missing Values; Duplicate Rows; Cardinality / Unique Values
- **evidence:** Saved code and outputs support each completed loading, dimension, schema, missingness, duplicate, and cardinality check.

## univariate_analysis

- **analysis_name:** Univariate Analysis
- **analysis_lens:** Supervised regression focused on understanding documented property attributes and continuous SalePrice before bivariate analysis and modeling.
- **source_notebook:** notebooks/02_Univariate_EDA.ipynb

### execution_status

- **executed:** Yes
- **errors:** 0
- **variables_profiled:** 82
- **rows_profiled:** 2930
- **output_truncation_detected:** No
- **code_cells:** 14
- **output_count:** 280
- **completion_check_passed:** Yes
- **notebook_errors:** 0
- **scope_and_method:** One-variable-at-a-time profiling. Raw values were not modified, imputed, removed, encoded, capped, or transformed. The notebook used pandas unlimited display settings and explicit NA parsing.

### per_variable_interpretations


#### Entry 1

- **name:** Order
- **role:** identifier
- **measurement_type:** discrete
- **description:** Observation number.

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 2

- **name:** PID
- **role:** identifier
- **measurement_type:** nominal
- **description:** Parcel identification number; can be used with the city website for parcel review.
- **interpretation:** Identifier-like field; excluded from ordinary property-predictor profiling.

#### Entry 3

- **name:** MS SubClass
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Identifies the type of dwelling involved in the sale.

##### interpretation

- 16 observed levels including missing values
- 5 levels occur in fewer than 1% of observations

#### Entry 4

- **name:** MS Zoning
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** General zoning classification of the sale.

##### interpretation

- 7 observed levels including missing values
- 4 levels occur in fewer than 1% of observations

#### Entry 5

- **name:** Lot Frontage
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Linear feet of street connected to the property.

##### interpretation

- strong right skew based on calculated skewness
- 187 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 490 observations are missing and excluded from numeric statistics

#### Entry 6

- **name:** Lot Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Lot size in square feet.

##### interpretation

- strong right skew based on calculated skewness
- 127 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 7

- **name:** Street
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of road access to the property.

##### interpretation

- 2 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations

#### Entry 8

- **name:** Alley
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of alley access to the property.

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 2732 observations are missing

#### Entry 9

- **name:** Lot Shape
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** General shape of the property.

##### interpretation

- 4 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 10

- **name:** Land Contour
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Flatness or terrain contour of the property.

##### interpretation

- 4 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 11

- **name:** Utilities
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Type of utilities available.

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

#### Entry 12

- **name:** Lot Config
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Lot configuration.

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 13

- **name:** Land Slope
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Slope of the property.

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations

#### Entry 14

- **name:** Neighborhood
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Physical location within Ames city limits.

##### interpretation

- 28 observed levels including missing values
- 7 levels occur in fewer than 1% of observations

#### Entry 15

- **name:** Condition 1
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Proximity to various conditions.

##### interpretation

- 9 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations

#### Entry 16

- **name:** Condition 2
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Proximity to various conditions when more than one is present.

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 17

- **name:** Bldg Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of dwelling.

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 18

- **name:** House Style
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Style of dwelling.

##### interpretation

- 8 observed levels including missing values
- 3 levels occur in fewer than 1% of observations

#### Entry 19

- **name:** Overall Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Rates the overall material and finish of the house, from very poor to very excellent.

##### interpretation

- 10 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 20

- **name:** Overall Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Rates the overall condition of the house, from very poor to very excellent.

##### interpretation

- 9 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 21

- **name:** Year Built
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Original construction date.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 9 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 22

- **name:** Year Remod/Add
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Remodel date; same as construction date if there were no remodeling or additions.

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 23

- **name:** Roof Style
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of roof.

##### interpretation

- 6 observed levels including missing values
- 4 levels occur in fewer than 1% of observations

#### Entry 24

- **name:** Roof Matl
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Roof material.

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 25

- **name:** Exterior 1st
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Primary exterior covering on the house.

##### interpretation

- 16 observed levels including missing values
- 6 levels occur in fewer than 1% of observations

#### Entry 26

- **name:** Exterior 2nd
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Secondary exterior covering on the house, if more than one material is used.

##### interpretation

- 17 observed levels including missing values
- 7 levels occur in fewer than 1% of observations

#### Entry 27

- **name:** Mas Vnr Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Masonry veneer type.

##### interpretation

- 5 observed levels including missing values
- 2 levels occur in fewer than 1% of observations
- 1775 observations are missing

#### Entry 28

- **name:** Mas Vnr Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Masonry veneer area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 200 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 23 observations are missing and excluded from numeric statistics

#### Entry 29

- **name:** Exter Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Evaluates the quality of the exterior material.

##### interpretation

- 4 observed levels including missing values

#### Entry 30

- **name:** Exter Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Evaluates the present condition of the exterior material.

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

#### Entry 31

- **name:** Foundation
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of foundation.

##### interpretation

- 6 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 32

- **name:** Bsmt Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Evaluates basement height; includes a no-basement level.

##### interpretation

- 6 observed levels including missing values
- 1 levels occur in fewer than 1% of observations
- 80 observations are missing

#### Entry 33

- **name:** Bsmt Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Evaluates the general condition of the basement.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations
- 80 observations are missing

#### Entry 34

- **name:** Bsmt Exposure
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Refers to walkout or garden-level wall exposure.

##### interpretation

- 5 observed levels including missing values
- 83 observations are missing

#### Entry 35

- **name:** BsmtFin Type 1
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Rating of the first basement finished area.

##### interpretation

- 7 observed levels including missing values
- 80 observations are missing

#### Entry 36

- **name:** BsmtFin SF 1
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Type 1 finished basement square feet.

##### interpretation

- strong right skew based on calculated skewness
- 15 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 37

- **name:** BsmtFin Type 2
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Rating of the second basement finished area when multiple types are present.

##### interpretation

- 7 observed levels including missing values
- one level accounts for at least 80% of observations
- 81 observations are missing

#### Entry 38

- **name:** BsmtFin SF 2
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Type 2 finished basement square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 351 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 39

- **name:** Bsmt Unf SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Unfinished basement area in square feet.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 56 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 40

- **name:** Total Bsmt SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Total basement area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- 123 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 41

- **name:** Heating
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of heating.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 5 levels occur in fewer than 1% of observations

#### Entry 42

- **name:** Heating QC
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Heating quality and condition.

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 43

- **name:** Central Air
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Central air conditioning availability.

##### interpretation

- 2 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 44

- **name:** Electrical
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Electrical system classification.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 1 observations are missing

#### Entry 45

- **name:** 1st Flr SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** First-floor area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- 43 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 46

- **name:** 2nd Flr SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Second-floor area in square feet.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values
- 8 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 47

- **name:** Low Qual Fin SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Low-quality finished area across all floors in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 40 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 48

- **name:** Gr Liv Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Above-grade ground-level living area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- 75 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 49

- **name:** Bsmt Full Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of full bathrooms in the basement.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values
- 2 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 2 observations are missing and excluded from numeric statistics

#### Entry 50

- **name:** Bsmt Half Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of half bathrooms in the basement.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 175 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 2 observations are missing and excluded from numeric statistics

#### Entry 51

- **name:** Full Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of full bathrooms above grade.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 4 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 52

- **name:** Half Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of half bathrooms above grade.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values

#### Entry 53

- **name:** Bedroom AbvGr
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of bedrooms above grade; basement bedrooms are not included.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 78 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 54

- **name:** Kitchen AbvGr
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of kitchens above grade.

##### interpretation

- strong right skew based on calculated skewness
- 134 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 55

- **name:** Kitchen Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Kitchen quality.

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 56

- **name:** TotRms AbvGrd
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Total rooms above grade; bathrooms are not included.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 51 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 57

- **name:** Functional
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Home functionality, assuming typical functionality unless deductions are warranted.

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations

#### Entry 58

- **name:** Fireplaces
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Number of fireplaces.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 13 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 59

- **name:** Fireplace Qu
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Fireplace quality; includes no fireplace.

##### interpretation

- 6 observed levels including missing values
- 1422 observations are missing

#### Entry 60

- **name:** Garage Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Garage location.

##### interpretation

- 7 observed levels including missing values
- 2 levels occur in fewer than 1% of observations
- 157 observations are missing

#### Entry 61

- **name:** Garage Yr Blt
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Year the garage was built.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 3 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 159 observations are missing and excluded from numeric statistics

#### Entry 62

- **name:** Garage Finish
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Interior finish of the garage; includes no garage.

##### interpretation

- 4 observed levels including missing values
- 159 observations are missing

#### Entry 63

- **name:** Garage Cars
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Garage size in car capacity.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 17 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 64

- **name:** Garage Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Garage size in square feet.

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 42 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 65

- **name:** Garage Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Garage quality; includes no garage.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 159 observations are missing

#### Entry 66

- **name:** Garage Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Garage condition; includes no garage.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 159 observations are missing

#### Entry 67

- **name:** Paved Drive
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Paved driveway status.

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 68

- **name:** Wood Deck SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Wood deck area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 67 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 69

- **name:** Open Porch SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Open porch area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- 159 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 70

- **name:** Enclosed Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Enclosed porch area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 459 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 71

- **name:** 3Ssn Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Three-season porch area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 37 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 72

- **name:** Screen Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Screen porch area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 256 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 73

- **name:** Pool Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Pool area in square feet.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 13 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 74

- **name:** Pool QC
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Pool quality; includes no pool.

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations
- 2917 observations are missing

#### Entry 75

- **name:** Fence
- **role:** predictor_candidate
- **measurement_type:** ordinal
- **description:** Fence quality; includes no fence.

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations
- 2358 observations are missing

#### Entry 76

- **name:** Misc Feature
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Miscellaneous feature not covered in other categories.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations
- 2824 observations are missing

#### Entry 77

- **name:** Misc Val
- **role:** predictor_candidate
- **measurement_type:** continuous
- **description:** Dollar value of a miscellaneous feature.

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 103 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 78

- **name:** Mo Sold
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Month sold (MM).

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 79

- **name:** Yr Sold
- **role:** predictor_candidate
- **measurement_type:** discrete
- **description:** Year sold (YYYY).

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 80

- **name:** Sale Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Type of sale.

##### interpretation

- 10 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 81

- **name:** Sale Condition
- **role:** predictor_candidate
- **measurement_type:** nominal
- **description:** Condition of sale.

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

#### Entry 82

- **name:** SalePrice
- **role:** target
- **measurement_type:** continuous
- **description:** Sale price in dollars.

##### interpretation

- strong right skew based on calculated skewness
- 137 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

### identifier_audit


#### Entry 1

- **name:** Order
- **missing_count:** 0
- **unique_count_including_missing:** 2930
- **is_unique:** Yes
- **minimum:** 1
- **maximum:** 2930
- **is_monotonic_increasing:** Yes
- **matches_row_position_plus_one:** Yes
- **interpretation:** Identifier-like field; excluded from ordinary property-predictor profiling.

#### Entry 2

- **name:** PID
- **missing_count:** 0
- **unique_count_including_missing:** 2930
- **is_unique:** Yes
- **minimum:** 526301100
- **maximum:** 1007100110
- **is_monotonic_increasing:** No
- **matches_row_position_plus_one:** No
- **interpretation:** Identifier-like field; excluded from ordinary property-predictor profiling.

### numeric_summary


#### Entry 1

- **name:** Order
- **role:** identifier
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 2930
- **minimum:** 1
- **p01:** 30.29
- **p05:** 147.45
- **q1:** 733.25
- **median:** 1465.5
- **q3:** 2197.75
- **p95:** 2783.55
- **p99:** 2900.71
- **maximum:** 2930
- **mean:** 1465.5
- **std:** 845.96247
- **iqr:** 1464.5
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 0.0
- **iqr_review_flag_count:** 0

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 2

- **name:** Lot Frontage
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2440
- **missing_count:** 490
- **missing_percentage:** 16.723549
- **unique_count_including_missing:** 129
- **minimum:** 21.0
- **p01:** 21.0
- **p05:** 32.0
- **q1:** 58.0
- **median:** 68.0
- **q3:** 80.0
- **p95:** 107.0
- **p99:** 135.61
- **maximum:** 313.0
- **mean:** 69.22459
- **std:** 23.365335
- **iqr:** 22.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 1.499067
- **iqr_review_flag_count:** 187

##### interpretation

- strong right skew based on calculated skewness
- 187 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 490 observations are missing and excluded from numeric statistics

#### Entry 3

- **name:** Lot Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 1960
- **minimum:** 1300
- **p01:** 1680.0
- **p05:** 3188.3
- **q1:** 7440.25
- **median:** 9436.5
- **q3:** 11555.25
- **p95:** 17131.0
- **p99:** 32988.92
- **maximum:** 215245
- **mean:** 10147.921843
- **std:** 7880.017759
- **iqr:** 4115.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 12.820898
- **iqr_review_flag_count:** 127

##### interpretation

- strong right skew based on calculated skewness
- 127 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 4

- **name:** Year Built
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 118
- **minimum:** 1872
- **p01:** 1900.0
- **p05:** 1915.0
- **q1:** 1954.0
- **median:** 1973.0
- **q3:** 2001.0
- **p95:** 2007.0
- **p99:** 2008.0
- **maximum:** 2010
- **mean:** 1971.356314
- **std:** 30.245361
- **iqr:** 47.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** -0.604462
- **iqr_review_flag_count:** 9

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 9 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 5

- **name:** Year Remod/Add
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 61
- **minimum:** 1950
- **p01:** 1950.0
- **p05:** 1950.0
- **q1:** 1965.0
- **median:** 1993.0
- **q3:** 2004.0
- **p95:** 2007.0
- **p99:** 2009.0
- **maximum:** 2010
- **mean:** 1984.266553
- **std:** 20.860286
- **iqr:** 39.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** -0.451863
- **iqr_review_flag_count:** 0

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 6

- **name:** Mas Vnr Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2907
- **missing_count:** 23
- **missing_percentage:** 0.784983
- **unique_count_including_missing:** 446
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 164.0
- **p95:** 466.0
- **p99:** 770.82
- **maximum:** 1600.0
- **mean:** 101.896801
- **std:** 179.112611
- **iqr:** 164.0
- **zero_count:** 1748
- **zero_percentage:** 60.130719
- **negative_count:** 0
- **skewness:** 2.606985
- **iqr_review_flag_count:** 200

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 200 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 23 observations are missing and excluded from numeric statistics

#### Entry 7

- **name:** BsmtFin SF 1
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 996
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 370.0
- **q3:** 734.0
- **p95:** 1274.0
- **p99:** 1634.88
- **maximum:** 5644.0
- **mean:** 442.629566
- **std:** 455.590839
- **iqr:** 734.0
- **zero_count:** 930
- **zero_percentage:** 31.751451
- **negative_count:** 0
- **skewness:** 1.416182
- **iqr_review_flag_count:** 15

##### interpretation

- strong right skew based on calculated skewness
- 15 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 8

- **name:** BsmtFin SF 2
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 275
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 435.0
- **p99:** 874.44
- **maximum:** 1526.0
- **mean:** 49.722431
- **std:** 169.168476
- **iqr:** 0.0
- **zero_count:** 2578
- **zero_percentage:** 88.016388
- **negative_count:** 0
- **skewness:** 4.139978
- **iqr_review_flag_count:** 351

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 351 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 9

- **name:** Bsmt Unf SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 1138
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 219.0
- **median:** 466.0
- **q3:** 802.0
- **p95:** 1473.6
- **p99:** 1776.16
- **maximum:** 2336.0
- **mean:** 559.262547
- **std:** 439.494153
- **iqr:** 583.0
- **zero_count:** 244
- **zero_percentage:** 8.330488
- **negative_count:** 0
- **skewness:** 0.923053
- **iqr_review_flag_count:** 56

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 56 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 10

- **name:** Total Bsmt SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 1059
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 453.0
- **q1:** 793.0
- **median:** 990.0
- **q3:** 1302.0
- **p95:** 1776.0
- **p99:** 2197.2
- **maximum:** 6110.0
- **mean:** 1051.614544
- **std:** 440.615067
- **iqr:** 509.0
- **zero_count:** 79
- **zero_percentage:** 2.697166
- **negative_count:** 0
- **skewness:** 1.156204
- **iqr_review_flag_count:** 123

##### interpretation

- strong right skew based on calculated skewness
- 123 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 11

- **name:** 1st Flr SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 1083
- **minimum:** 334
- **p01:** 520.0
- **p05:** 665.45
- **q1:** 876.25
- **median:** 1084.0
- **q3:** 1384.0
- **p95:** 1829.55
- **p99:** 2286.81
- **maximum:** 5095
- **mean:** 1159.557679
- **std:** 391.890885
- **iqr:** 507.75
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 1.469429
- **iqr_review_flag_count:** 43

##### interpretation

- strong right skew based on calculated skewness
- 43 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 12

- **name:** 2nd Flr SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 635
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 703.75
- **p95:** 1130.1
- **p99:** 1399.1
- **maximum:** 2065
- **mean:** 335.455973
- **std:** 428.395715
- **iqr:** 703.75
- **zero_count:** 1678
- **zero_percentage:** 57.269625
- **negative_count:** 0
- **skewness:** 0.866457
- **iqr_review_flag_count:** 8

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values
- 8 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 13

- **name:** Low Qual Fin SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 36
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 0.0
- **p99:** 152.52
- **maximum:** 1064
- **mean:** 4.676792
- **std:** 46.31051
- **iqr:** 0.0
- **zero_count:** 2890
- **zero_percentage:** 98.634812
- **negative_count:** 0
- **skewness:** 12.118162
- **iqr_review_flag_count:** 40

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 40 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 14

- **name:** Gr Liv Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 1292
- **minimum:** 334
- **p01:** 677.51
- **p05:** 861.0
- **q1:** 1126.0
- **median:** 1442.0
- **q3:** 1742.75
- **p95:** 2463.1
- **p99:** 2930.66
- **maximum:** 5642
- **mean:** 1499.690444
- **std:** 505.508887
- **iqr:** 616.75
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 1.27411
- **iqr_review_flag_count:** 75

##### interpretation

- strong right skew based on calculated skewness
- 75 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 15

- **name:** Bsmt Full Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2928
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **unique_count_including_missing:** 5
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 1.0
- **p95:** 1.0
- **p99:** 2.0
- **maximum:** 3.0
- **mean:** 0.431352
- **std:** 0.52482
- **iqr:** 1.0
- **zero_count:** 1707
- **zero_percentage:** 58.29918
- **negative_count:** 0
- **skewness:** 0.616639
- **iqr_review_flag_count:** 2

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values
- 2 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 2 observations are missing and excluded from numeric statistics

#### Entry 16

- **name:** Bsmt Half Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2928
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **unique_count_including_missing:** 4
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 1.0
- **p99:** 1.0
- **maximum:** 2.0
- **mean:** 0.061134
- **std:** 0.245254
- **iqr:** 0.0
- **zero_count:** 2753
- **zero_percentage:** 94.023224
- **negative_count:** 0
- **skewness:** 3.940795
- **iqr_review_flag_count:** 175

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 175 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 2 observations are missing and excluded from numeric statistics

#### Entry 17

- **name:** Full Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 5
- **minimum:** 0
- **p01:** 1.0
- **p05:** 1.0
- **q1:** 1.0
- **median:** 2.0
- **q3:** 2.0
- **p95:** 2.0
- **p99:** 3.0
- **maximum:** 4
- **mean:** 1.566553
- **std:** 0.552941
- **iqr:** 1.0
- **zero_count:** 12
- **zero_percentage:** 0.409556
- **negative_count:** 0
- **skewness:** 0.171952
- **iqr_review_flag_count:** 4

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 4 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 18

- **name:** Half Bath
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 3
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 1.0
- **p95:** 1.0
- **p99:** 1.0
- **maximum:** 2
- **mean:** 0.379522
- **std:** 0.502629
- **iqr:** 1.0
- **zero_count:** 1843
- **zero_percentage:** 62.901024
- **negative_count:** 0
- **skewness:** 0.697713
- **iqr_review_flag_count:** 0

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- zero-heavy among observed values

#### Entry 19

- **name:** Bedroom AbvGr
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 8
- **minimum:** 0
- **p01:** 1.0
- **p05:** 2.0
- **q1:** 2.0
- **median:** 3.0
- **q3:** 3.0
- **p95:** 4.0
- **p99:** 5.0
- **maximum:** 8
- **mean:** 2.854266
- **std:** 0.827731
- **iqr:** 1.0
- **zero_count:** 8
- **zero_percentage:** 0.273038
- **negative_count:** 0
- **skewness:** 0.305694
- **iqr_review_flag_count:** 78

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 78 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 20

- **name:** Kitchen AbvGr
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 4
- **minimum:** 0
- **p01:** 1.0
- **p05:** 1.0
- **q1:** 1.0
- **median:** 1.0
- **q3:** 1.0
- **p95:** 1.0
- **p99:** 2.0
- **maximum:** 3
- **mean:** 1.044369
- **std:** 0.214076
- **iqr:** 0.0
- **zero_count:** 3
- **zero_percentage:** 0.102389
- **negative_count:** 0
- **skewness:** 4.313825
- **iqr_review_flag_count:** 134

##### interpretation

- strong right skew based on calculated skewness
- 134 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 21

- **name:** TotRms AbvGrd
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 14
- **minimum:** 2
- **p01:** 4.0
- **p05:** 4.0
- **q1:** 5.0
- **median:** 6.0
- **q3:** 7.0
- **p95:** 9.0
- **p99:** 11.0
- **maximum:** 15
- **mean:** 6.443003
- **std:** 1.572964
- **iqr:** 2.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 0.753543
- **iqr_review_flag_count:** 51

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 51 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 22

- **name:** Fireplaces
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 5
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 1.0
- **q3:** 1.0
- **p95:** 2.0
- **p99:** 2.0
- **maximum:** 4
- **mean:** 0.599317
- **std:** 0.647921
- **iqr:** 1.0
- **zero_count:** 1422
- **zero_percentage:** 48.532423
- **negative_count:** 0
- **skewness:** 0.739215
- **iqr_review_flag_count:** 13

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 13 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 23

- **name:** Garage Yr Blt
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **unique_count_including_missing:** 104
- **minimum:** 1895.0
- **p01:** 1915.0
- **p05:** 1928.0
- **q1:** 1960.0
- **median:** 1979.0
- **q3:** 2002.0
- **p95:** 2007.0
- **p99:** 2009.0
- **maximum:** 2207.0
- **mean:** 1978.132443
- **std:** 25.528411
- **iqr:** 42.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** -0.384672
- **iqr_review_flag_count:** 3

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 3 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 159 observations are missing and excluded from numeric statistics

#### Entry 24

- **name:** Garage Cars
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 7
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 1.0
- **median:** 2.0
- **q3:** 2.0
- **p95:** 3.0
- **p99:** 3.0
- **maximum:** 5.0
- **mean:** 1.766815
- **std:** 0.760566
- **iqr:** 1.0
- **zero_count:** 157
- **zero_percentage:** 5.360191
- **negative_count:** 0
- **skewness:** -0.219836
- **iqr_review_flag_count:** 17

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 17 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 25

- **name:** Garage Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **unique_count_including_missing:** 604
- **minimum:** 0.0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 320.0
- **median:** 480.0
- **q3:** 576.0
- **p95:** 856.0
- **p99:** 1019.16
- **maximum:** 1488.0
- **mean:** 472.819734
- **std:** 215.046549
- **iqr:** 256.0
- **zero_count:** 157
- **zero_percentage:** 5.360191
- **negative_count:** 0
- **skewness:** 0.241994
- **iqr_review_flag_count:** 42

##### interpretation

- not strongly skewed by the +/-1 skewness rule
- 42 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error
- 1 observations are missing and excluded from numeric statistics

#### Entry 26

- **name:** Wood Deck SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 380
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 168.0
- **p95:** 327.55
- **p99:** 500.71
- **maximum:** 1424
- **mean:** 93.751877
- **std:** 126.361562
- **iqr:** 168.0
- **zero_count:** 1526
- **zero_percentage:** 52.081911
- **negative_count:** 0
- **skewness:** 1.842678
- **iqr_review_flag_count:** 67

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 67 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 27

- **name:** Open Porch SF
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 252
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 27.0
- **q3:** 70.0
- **p95:** 182.55
- **p99:** 284.13
- **maximum:** 742
- **mean:** 47.533447
- **std:** 67.4834
- **iqr:** 70.0
- **zero_count:** 1300
- **zero_percentage:** 44.368601
- **negative_count:** 0
- **skewness:** 2.535386
- **iqr_review_flag_count:** 159

##### interpretation

- strong right skew based on calculated skewness
- 159 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 28

- **name:** Enclosed Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 183
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 176.0
- **p99:** 264.0
- **maximum:** 1012
- **mean:** 23.011604
- **std:** 64.139059
- **iqr:** 0.0
- **zero_count:** 2471
- **zero_percentage:** 84.334471
- **negative_count:** 0
- **skewness:** 4.014446
- **iqr_review_flag_count:** 459

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 459 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 29

- **name:** 3Ssn Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 31
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 0.0
- **p99:** 144.0
- **maximum:** 508
- **mean:** 2.592491
- **std:** 25.141331
- **iqr:** 0.0
- **zero_count:** 2893
- **zero_percentage:** 98.737201
- **negative_count:** 0
- **skewness:** 11.403795
- **iqr_review_flag_count:** 37

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 37 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 30

- **name:** Screen Porch
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 121
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 161.0
- **p99:** 259.71
- **maximum:** 576
- **mean:** 16.002048
- **std:** 56.08737
- **iqr:** 0.0
- **zero_count:** 2674
- **zero_percentage:** 91.262799
- **negative_count:** 0
- **skewness:** 3.957467
- **iqr_review_flag_count:** 256

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 256 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 31

- **name:** Pool Area
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 14
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 0.0
- **p99:** 0.0
- **maximum:** 800
- **mean:** 2.243345
- **std:** 35.597181
- **iqr:** 0.0
- **zero_count:** 2917
- **zero_percentage:** 99.556314
- **negative_count:** 0
- **skewness:** 16.939142
- **iqr_review_flag_count:** 13

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 13 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 32

- **name:** Misc Val
- **role:** predictor_candidate
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 38
- **minimum:** 0
- **p01:** 0.0
- **p05:** 0.0
- **q1:** 0.0
- **median:** 0.0
- **q3:** 0.0
- **p95:** 0.0
- **p99:** 971.0
- **maximum:** 17000
- **mean:** 50.635154
- **std:** 566.344288
- **iqr:** 0.0
- **zero_count:** 2827
- **zero_percentage:** 96.484642
- **negative_count:** 0
- **skewness:** 21.999788
- **iqr_review_flag_count:** 103

##### interpretation

- strong right skew based on calculated skewness
- zero-heavy among observed values
- 103 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

#### Entry 33

- **name:** Mo Sold
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 12
- **minimum:** 1
- **p01:** 1.0
- **p05:** 2.0
- **q1:** 4.0
- **median:** 6.0
- **q3:** 8.0
- **p95:** 11.0
- **p99:** 12.0
- **maximum:** 12
- **mean:** 6.216041
- **std:** 2.714492
- **iqr:** 4.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 0.192596
- **iqr_review_flag_count:** 0

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 34

- **name:** Yr Sold
- **role:** predictor_candidate
- **measurement_type:** discrete
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 5
- **minimum:** 2006
- **p01:** 2006.0
- **p05:** 2006.0
- **q1:** 2007.0
- **median:** 2008.0
- **q3:** 2009.0
- **p95:** 2010.0
- **p99:** 2010.0
- **maximum:** 2010
- **mean:** 2007.790444
- **std:** 1.316613
- **iqr:** 2.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 0.134862
- **iqr_review_flag_count:** 0

##### interpretation

- not strongly skewed by the +/-1 skewness rule

#### Entry 35

- **name:** SalePrice
- **role:** target
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **unique_count_including_missing:** 1032
- **minimum:** 12789
- **p01:** 61756.07
- **p05:** 87500.0
- **q1:** 129500.0
- **median:** 160000.0
- **q3:** 213500.0
- **p95:** 335000.0
- **p99:** 456666.37
- **maximum:** 755000
- **mean:** 180796.060068
- **std:** 79886.692357
- **iqr:** 84000.0
- **zero_count:** 0
- **zero_percentage:** 0.0
- **negative_count:** 0
- **skewness:** 1.7435
- **iqr_review_flag_count:** 137

##### interpretation

- strong right skew based on calculated skewness
- 137 observations flagged by the 1.5-IQR review rule; this is not a confirmed data error

### categorical_frequency_distributions


#### Entry 1

- **name:** MS SubClass
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 16
- **most_frequent_category:** 20
- **most_frequent_count:** 1079
- **least_frequent_category:** 150
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 5

##### frequency_distribution


###### Entry 1

- **value:** 20
- **count:** 1079
- **percentage:** 36.825939

###### Entry 2

- **value:** 60
- **count:** 575
- **percentage:** 19.624573

###### Entry 3

- **value:** 50
- **count:** 287
- **percentage:** 9.795222

###### Entry 4

- **value:** 120
- **count:** 192
- **percentage:** 6.552901

###### Entry 5

- **value:** 30
- **count:** 139
- **percentage:** 4.744027

###### Entry 6

- **value:** 160
- **count:** 129
- **percentage:** 4.40273

###### Entry 7

- **value:** 70
- **count:** 128
- **percentage:** 4.368601

###### Entry 8

- **value:** 80
- **count:** 118
- **percentage:** 4.027304

###### Entry 9

- **value:** 90
- **count:** 109
- **percentage:** 3.720137

###### Entry 10

- **value:** 190
- **count:** 61
- **percentage:** 2.081911

###### Entry 11

- **value:** 85
- **count:** 48
- **percentage:** 1.638225

###### Entry 12

- **value:** 75
- **count:** 23
- **percentage:** 0.784983

###### Entry 13

- **value:** 45
- **count:** 18
- **percentage:** 0.614334

###### Entry 14

- **value:** 180
- **count:** 17
- **percentage:** 0.580205

###### Entry 15

- **value:** 40
- **count:** 6
- **percentage:** 0.204778

###### Entry 16

- **value:** 150
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 16 observed levels including missing values
- 5 levels occur in fewer than 1% of observations

#### Entry 2

- **name:** MS Zoning
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 7
- **most_frequent_category:** RL
- **most_frequent_count:** 2273
- **least_frequent_category:** A (agr)
- **least_frequent_count:** 2
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** RL
- **count:** 2273
- **percentage:** 77.576792

###### Entry 2

- **value:** RM
- **count:** 462
- **percentage:** 15.767918

###### Entry 3

- **value:** FV
- **count:** 139
- **percentage:** 4.744027

###### Entry 4

- **value:** RH
- **count:** 27
- **percentage:** 0.921502

###### Entry 5

- **value:** C (all)
- **count:** 25
- **percentage:** 0.853242

###### Entry 6

- **value:** I (all)
- **count:** 2
- **percentage:** 0.068259

###### Entry 7

- **value:** A (agr)
- **count:** 2
- **percentage:** 0.068259

##### interpretation

- 7 observed levels including missing values
- 4 levels occur in fewer than 1% of observations

#### Entry 3

- **name:** Street
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 2
- **most_frequent_category:** Pave
- **most_frequent_count:** 2918
- **least_frequent_category:** Grvl
- **least_frequent_count:** 12
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Pave
- **count:** 2918
- **percentage:** 99.590444

###### Entry 2

- **value:** Grvl
- **count:** 12
- **percentage:** 0.409556

##### interpretation

- 2 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations

#### Entry 4

- **name:** Alley
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 198
- **missing_count:** 2732
- **missing_percentage:** 93.242321
- **category_count_including_missing:** 3
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 2732
- **least_frequent_category:** Pave
- **least_frequent_count:** 78
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 2732
- **percentage:** 93.242321

###### Entry 2

- **value:** Grvl
- **count:** 120
- **percentage:** 4.095563

###### Entry 3

- **value:** Pave
- **count:** 78
- **percentage:** 2.662116

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 2732 observations are missing

#### Entry 5

- **name:** Lot Shape
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- IR3
- IR2
- IR1
- Reg
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 4
- **most_frequent_category:** Reg
- **most_frequent_count:** 1859
- **least_frequent_category:** IR3
- **least_frequent_count:** 16
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Reg
- **count:** 1859
- **percentage:** 63.447099

###### Entry 2

- **value:** IR1
- **count:** 979
- **percentage:** 33.412969

###### Entry 3

- **value:** IR2
- **count:** 76
- **percentage:** 2.593857

###### Entry 4

- **value:** IR3
- **count:** 16
- **percentage:** 0.546075

##### interpretation

- 4 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 6

- **name:** Land Contour
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 4
- **most_frequent_category:** Lvl
- **most_frequent_count:** 2633
- **least_frequent_category:** Low
- **least_frequent_count:** 60
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Lvl
- **count:** 2633
- **percentage:** 89.863481

###### Entry 2

- **value:** HLS
- **count:** 120
- **percentage:** 4.095563

###### Entry 3

- **value:** Bnk
- **count:** 117
- **percentage:** 3.993174

###### Entry 4

- **value:** Low
- **count:** 60
- **percentage:** 2.047782

##### interpretation

- 4 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 7

- **name:** Utilities
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- ELO
- NoSeWa
- NoSewr
- AllPub
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 3
- **most_frequent_category:** AllPub
- **most_frequent_count:** 2927
- **least_frequent_category:** NoSeWa
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** AllPub
- **count:** 2927
- **percentage:** 99.897611

###### Entry 2

- **value:** NoSewr
- **count:** 2
- **percentage:** 0.068259

###### Entry 3

- **value:** NoSeWa
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

#### Entry 8

- **name:** Lot Config
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 5
- **most_frequent_category:** Inside
- **most_frequent_count:** 2140
- **least_frequent_category:** FR3
- **least_frequent_count:** 14
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Inside
- **count:** 2140
- **percentage:** 73.037543

###### Entry 2

- **value:** Corner
- **count:** 511
- **percentage:** 17.440273

###### Entry 3

- **value:** CulDSac
- **count:** 180
- **percentage:** 6.143345

###### Entry 4

- **value:** FR2
- **count:** 85
- **percentage:** 2.901024

###### Entry 5

- **value:** FR3
- **count:** 14
- **percentage:** 0.477816

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 9

- **name:** Land Slope
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Gtl
- Mod
- Sev
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 3
- **most_frequent_category:** Gtl
- **most_frequent_count:** 2789
- **least_frequent_category:** Sev
- **least_frequent_count:** 16
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Gtl
- **count:** 2789
- **percentage:** 95.187713

###### Entry 2

- **value:** Mod
- **count:** 125
- **percentage:** 4.266212

###### Entry 3

- **value:** Sev
- **count:** 16
- **percentage:** 0.546075

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations

#### Entry 10

- **name:** Neighborhood
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 28
- **most_frequent_category:** NAmes
- **most_frequent_count:** 443
- **least_frequent_category:** Landmrk
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 7

##### frequency_distribution


###### Entry 1

- **value:** NAmes
- **count:** 443
- **percentage:** 15.119454

###### Entry 2

- **value:** CollgCr
- **count:** 267
- **percentage:** 9.112628

###### Entry 3

- **value:** OldTown
- **count:** 239
- **percentage:** 8.156997

###### Entry 4

- **value:** Edwards
- **count:** 194
- **percentage:** 6.62116

###### Entry 5

- **value:** Somerst
- **count:** 182
- **percentage:** 6.211604

###### Entry 6

- **value:** NridgHt
- **count:** 166
- **percentage:** 5.665529

###### Entry 7

- **value:** Gilbert
- **count:** 165
- **percentage:** 5.631399

###### Entry 8

- **value:** Sawyer
- **count:** 151
- **percentage:** 5.153584

###### Entry 9

- **value:** NWAmes
- **count:** 131
- **percentage:** 4.47099

###### Entry 10

- **value:** SawyerW
- **count:** 125
- **percentage:** 4.266212

###### Entry 11

- **value:** Mitchel
- **count:** 114
- **percentage:** 3.890785

###### Entry 12

- **value:** BrkSide
- **count:** 108
- **percentage:** 3.686007

###### Entry 13

- **value:** Crawfor
- **count:** 103
- **percentage:** 3.515358

###### Entry 14

- **value:** IDOTRR
- **count:** 93
- **percentage:** 3.174061

###### Entry 15

- **value:** Timber
- **count:** 72
- **percentage:** 2.457338

###### Entry 16

- **value:** NoRidge
- **count:** 71
- **percentage:** 2.423208

###### Entry 17

- **value:** StoneBr
- **count:** 51
- **percentage:** 1.740614

###### Entry 18

- **value:** SWISU
- **count:** 48
- **percentage:** 1.638225

###### Entry 19

- **value:** ClearCr
- **count:** 44
- **percentage:** 1.501706

###### Entry 20

- **value:** MeadowV
- **count:** 37
- **percentage:** 1.262799

###### Entry 21

- **value:** BrDale
- **count:** 30
- **percentage:** 1.023891

###### Entry 22

- **value:** Blmngtn
- **count:** 28
- **percentage:** 0.955631

###### Entry 23

- **value:** Veenker
- **count:** 24
- **percentage:** 0.819113

###### Entry 24

- **value:** NPkVill
- **count:** 23
- **percentage:** 0.784983

###### Entry 25

- **value:** Blueste
- **count:** 10
- **percentage:** 0.341297

###### Entry 26

- **value:** Greens
- **count:** 8
- **percentage:** 0.273038

###### Entry 27

- **value:** GrnHill
- **count:** 2
- **percentage:** 0.068259

###### Entry 28

- **value:** Landmrk
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 28 observed levels including missing values
- 7 levels occur in fewer than 1% of observations

#### Entry 11

- **name:** Condition 1
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 9
- **most_frequent_category:** Norm
- **most_frequent_count:** 2522
- **least_frequent_category:** RRNe
- **least_frequent_count:** 6
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** Norm
- **count:** 2522
- **percentage:** 86.075085

###### Entry 2

- **value:** Feedr
- **count:** 164
- **percentage:** 5.59727

###### Entry 3

- **value:** Artery
- **count:** 92
- **percentage:** 3.139932

###### Entry 4

- **value:** RRAn
- **count:** 50
- **percentage:** 1.706485

###### Entry 5

- **value:** PosN
- **count:** 39
- **percentage:** 1.331058

###### Entry 6

- **value:** RRAe
- **count:** 28
- **percentage:** 0.955631

###### Entry 7

- **value:** PosA
- **count:** 20
- **percentage:** 0.682594

###### Entry 8

- **value:** RRNn
- **count:** 9
- **percentage:** 0.307167

###### Entry 9

- **value:** RRNe
- **count:** 6
- **percentage:** 0.204778

##### interpretation

- 9 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations

#### Entry 12

- **name:** Condition 2
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 8
- **most_frequent_category:** Norm
- **most_frequent_count:** 2900
- **least_frequent_category:** RRAn
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 7

##### frequency_distribution


###### Entry 1

- **value:** Norm
- **count:** 2900
- **percentage:** 98.976109

###### Entry 2

- **value:** Feedr
- **count:** 13
- **percentage:** 0.443686

###### Entry 3

- **value:** Artery
- **count:** 5
- **percentage:** 0.170648

###### Entry 4

- **value:** PosA
- **count:** 4
- **percentage:** 0.136519

###### Entry 5

- **value:** PosN
- **count:** 4
- **percentage:** 0.136519

###### Entry 6

- **value:** RRNn
- **count:** 2
- **percentage:** 0.068259

###### Entry 7

- **value:** RRAe
- **count:** 1
- **percentage:** 0.03413

###### Entry 8

- **value:** RRAn
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 13

- **name:** Bldg Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 5
- **most_frequent_category:** 1Fam
- **most_frequent_count:** 2425
- **least_frequent_category:** 2fmCon
- **least_frequent_count:** 62
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** 1Fam
- **count:** 2425
- **percentage:** 82.764505

###### Entry 2

- **value:** TwnhsE
- **count:** 233
- **percentage:** 7.952218

###### Entry 3

- **value:** Duplex
- **count:** 109
- **percentage:** 3.720137

###### Entry 4

- **value:** Twnhs
- **count:** 101
- **percentage:** 3.447099

###### Entry 5

- **value:** 2fmCon
- **count:** 62
- **percentage:** 2.116041

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 14

- **name:** House Style
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 8
- **most_frequent_category:** 1Story
- **most_frequent_count:** 1481
- **least_frequent_category:** 2.5Fin
- **least_frequent_count:** 8
- **rare_category_count_below_1_percent:** 3

##### frequency_distribution


###### Entry 1

- **value:** 1Story
- **count:** 1481
- **percentage:** 50.546075

###### Entry 2

- **value:** 2Story
- **count:** 873
- **percentage:** 29.795222

###### Entry 3

- **value:** 1.5Fin
- **count:** 314
- **percentage:** 10.716724

###### Entry 4

- **value:** SLvl
- **count:** 128
- **percentage:** 4.368601

###### Entry 5

- **value:** SFoyer
- **count:** 83
- **percentage:** 2.832765

###### Entry 6

- **value:** 2.5Unf
- **count:** 24
- **percentage:** 0.819113

###### Entry 7

- **value:** 1.5Unf
- **count:** 19
- **percentage:** 0.648464

###### Entry 8

- **value:** 2.5Fin
- **count:** 8
- **percentage:** 0.273038

##### interpretation

- 8 observed levels including missing values
- 3 levels occur in fewer than 1% of observations

#### Entry 15

- **name:** Overall Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 10
- **most_frequent_category:** 5
- **most_frequent_count:** 825
- **least_frequent_category:** 1
- **least_frequent_count:** 4
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** 5
- **count:** 825
- **percentage:** 28.156997

###### Entry 2

- **value:** 6
- **count:** 732
- **percentage:** 24.982935

###### Entry 3

- **value:** 7
- **count:** 602
- **percentage:** 20.546075

###### Entry 4

- **value:** 8
- **count:** 350
- **percentage:** 11.945392

###### Entry 5

- **value:** 4
- **count:** 226
- **percentage:** 7.713311

###### Entry 6

- **value:** 9
- **count:** 107
- **percentage:** 3.651877

###### Entry 7

- **value:** 3
- **count:** 40
- **percentage:** 1.365188

###### Entry 8

- **value:** 10
- **count:** 31
- **percentage:** 1.05802

###### Entry 9

- **value:** 2
- **count:** 13
- **percentage:** 0.443686

###### Entry 10

- **value:** 1
- **count:** 4
- **percentage:** 0.136519

##### interpretation

- 10 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 16

- **name:** Overall Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 9
- **most_frequent_category:** 5
- **most_frequent_count:** 1654
- **least_frequent_category:** 1
- **least_frequent_count:** 7
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** 5
- **count:** 1654
- **percentage:** 56.450512

###### Entry 2

- **value:** 6
- **count:** 533
- **percentage:** 18.191126

###### Entry 3

- **value:** 7
- **count:** 390
- **percentage:** 13.31058

###### Entry 4

- **value:** 8
- **count:** 144
- **percentage:** 4.914676

###### Entry 5

- **value:** 4
- **count:** 101
- **percentage:** 3.447099

###### Entry 6

- **value:** 3
- **count:** 50
- **percentage:** 1.706485

###### Entry 7

- **value:** 9
- **count:** 41
- **percentage:** 1.399317

###### Entry 8

- **value:** 2
- **count:** 10
- **percentage:** 0.341297

###### Entry 9

- **value:** 1
- **count:** 7
- **percentage:** 0.238908

##### interpretation

- 9 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 17

- **name:** Roof Style
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 6
- **most_frequent_category:** Gable
- **most_frequent_count:** 2321
- **least_frequent_category:** Shed
- **least_frequent_count:** 5
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** Gable
- **count:** 2321
- **percentage:** 79.215017

###### Entry 2

- **value:** Hip
- **count:** 551
- **percentage:** 18.805461

###### Entry 3

- **value:** Gambrel
- **count:** 22
- **percentage:** 0.750853

###### Entry 4

- **value:** Flat
- **count:** 20
- **percentage:** 0.682594

###### Entry 5

- **value:** Mansard
- **count:** 11
- **percentage:** 0.375427

###### Entry 6

- **value:** Shed
- **count:** 5
- **percentage:** 0.170648

##### interpretation

- 6 observed levels including missing values
- 4 levels occur in fewer than 1% of observations

#### Entry 18

- **name:** Roof Matl
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 8
- **most_frequent_category:** CompShg
- **most_frequent_count:** 2887
- **least_frequent_category:** Metal
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 7

##### frequency_distribution


###### Entry 1

- **value:** CompShg
- **count:** 2887
- **percentage:** 98.532423

###### Entry 2

- **value:** Tar&Grv
- **count:** 23
- **percentage:** 0.784983

###### Entry 3

- **value:** WdShake
- **count:** 9
- **percentage:** 0.307167

###### Entry 4

- **value:** WdShngl
- **count:** 7
- **percentage:** 0.238908

###### Entry 5

- **value:** Membran
- **count:** 1
- **percentage:** 0.03413

###### Entry 6

- **value:** ClyTile
- **count:** 1
- **percentage:** 0.03413

###### Entry 7

- **value:** Roll
- **count:** 1
- **percentage:** 0.03413

###### Entry 8

- **value:** Metal
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 19

- **name:** Exterior 1st
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 16
- **most_frequent_category:** VinylSd
- **most_frequent_count:** 1026
- **least_frequent_category:** ImStucc
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 6

##### frequency_distribution


###### Entry 1

- **value:** VinylSd
- **count:** 1026
- **percentage:** 35.017065

###### Entry 2

- **value:** MetalSd
- **count:** 450
- **percentage:** 15.358362

###### Entry 3

- **value:** HdBoard
- **count:** 442
- **percentage:** 15.085324

###### Entry 4

- **value:** Wd Sdng
- **count:** 420
- **percentage:** 14.334471

###### Entry 5

- **value:** Plywood
- **count:** 221
- **percentage:** 7.542662

###### Entry 6

- **value:** CemntBd
- **count:** 126
- **percentage:** 4.300341

###### Entry 7

- **value:** BrkFace
- **count:** 88
- **percentage:** 3.003413

###### Entry 8

- **value:** WdShing
- **count:** 56
- **percentage:** 1.911263

###### Entry 9

- **value:** AsbShng
- **count:** 44
- **percentage:** 1.501706

###### Entry 10

- **value:** Stucco
- **count:** 43
- **percentage:** 1.467577

###### Entry 11

- **value:** BrkComm
- **count:** 6
- **percentage:** 0.204778

###### Entry 12

- **value:** AsphShn
- **count:** 2
- **percentage:** 0.068259

###### Entry 13

- **value:** CBlock
- **count:** 2
- **percentage:** 0.068259

###### Entry 14

- **value:** Stone
- **count:** 2
- **percentage:** 0.068259

###### Entry 15

- **value:** PreCast
- **count:** 1
- **percentage:** 0.03413

###### Entry 16

- **value:** ImStucc
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 16 observed levels including missing values
- 6 levels occur in fewer than 1% of observations

#### Entry 20

- **name:** Exterior 2nd
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 17
- **most_frequent_category:** VinylSd
- **most_frequent_count:** 1015
- **least_frequent_category:** Other
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 7

##### frequency_distribution


###### Entry 1

- **value:** VinylSd
- **count:** 1015
- **percentage:** 34.641638

###### Entry 2

- **value:** MetalSd
- **count:** 447
- **percentage:** 15.255973

###### Entry 3

- **value:** HdBoard
- **count:** 406
- **percentage:** 13.856655

###### Entry 4

- **value:** Wd Sdng
- **count:** 397
- **percentage:** 13.549488

###### Entry 5

- **value:** Plywood
- **count:** 274
- **percentage:** 9.351536

###### Entry 6

- **value:** CmentBd
- **count:** 126
- **percentage:** 4.300341

###### Entry 7

- **value:** Wd Shng
- **count:** 81
- **percentage:** 2.764505

###### Entry 8

- **value:** BrkFace
- **count:** 47
- **percentage:** 1.604096

###### Entry 9

- **value:** Stucco
- **count:** 47
- **percentage:** 1.604096

###### Entry 10

- **value:** AsbShng
- **count:** 38
- **percentage:** 1.296928

###### Entry 11

- **value:** Brk Cmn
- **count:** 22
- **percentage:** 0.750853

###### Entry 12

- **value:** ImStucc
- **count:** 15
- **percentage:** 0.511945

###### Entry 13

- **value:** Stone
- **count:** 6
- **percentage:** 0.204778

###### Entry 14

- **value:** AsphShn
- **count:** 4
- **percentage:** 0.136519

###### Entry 15

- **value:** CBlock
- **count:** 3
- **percentage:** 0.102389

###### Entry 16

- **value:** PreCast
- **count:** 1
- **percentage:** 0.03413

###### Entry 17

- **value:** Other
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 17 observed levels including missing values
- 7 levels occur in fewer than 1% of observations

#### Entry 21

- **name:** Mas Vnr Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 1155
- **missing_count:** 1775
- **missing_percentage:** 60.580205
- **category_count_including_missing:** 5
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 1775
- **least_frequent_category:** CBlock
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 1775
- **percentage:** 60.580205

###### Entry 2

- **value:** BrkFace
- **count:** 880
- **percentage:** 30.03413

###### Entry 3

- **value:** Stone
- **count:** 249
- **percentage:** 8.498294

###### Entry 4

- **value:** BrkCmn
- **count:** 25
- **percentage:** 0.853242

###### Entry 5

- **value:** CBlock
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 5 observed levels including missing values
- 2 levels occur in fewer than 1% of observations
- 1775 observations are missing

#### Entry 22

- **name:** Exter Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 4
- **most_frequent_category:** TA
- **most_frequent_count:** 1799
- **least_frequent_category:** Fa
- **least_frequent_count:** 35
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 1799
- **percentage:** 61.399317

###### Entry 2

- **value:** Gd
- **count:** 989
- **percentage:** 33.754266

###### Entry 3

- **value:** Ex
- **count:** 107
- **percentage:** 3.651877

###### Entry 4

- **value:** Fa
- **count:** 35
- **percentage:** 1.194539

##### interpretation

- 4 observed levels including missing values

#### Entry 23

- **name:** Exter Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 5
- **most_frequent_category:** TA
- **most_frequent_count:** 2549
- **least_frequent_category:** Po
- **least_frequent_count:** 3
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 2549
- **percentage:** 86.996587

###### Entry 2

- **value:** Gd
- **count:** 299
- **percentage:** 10.204778

###### Entry 3

- **value:** Fa
- **count:** 67
- **percentage:** 2.286689

###### Entry 4

- **value:** Ex
- **count:** 12
- **percentage:** 0.409556

###### Entry 5

- **value:** Po
- **count:** 3
- **percentage:** 0.102389

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

#### Entry 24

- **name:** Foundation
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 6
- **most_frequent_category:** PConc
- **most_frequent_count:** 1310
- **least_frequent_category:** Wood
- **least_frequent_count:** 5
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** PConc
- **count:** 1310
- **percentage:** 44.709898

###### Entry 2

- **value:** CBlock
- **count:** 1244
- **percentage:** 42.457338

###### Entry 3

- **value:** BrkTil
- **count:** 311
- **percentage:** 10.614334

###### Entry 4

- **value:** Slab
- **count:** 49
- **percentage:** 1.672355

###### Entry 5

- **value:** Stone
- **count:** 11
- **percentage:** 0.375427

###### Entry 6

- **value:** Wood
- **count:** 5
- **percentage:** 0.170648

##### interpretation

- 6 observed levels including missing values
- 2 levels occur in fewer than 1% of observations

#### Entry 25

- **name:** Bsmt Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **category_count_including_missing:** 6
- **most_frequent_category:** TA
- **most_frequent_count:** 1283
- **least_frequent_category:** Po
- **least_frequent_count:** 2
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 1283
- **percentage:** 43.788396

###### Entry 2

- **value:** Gd
- **count:** 1219
- **percentage:** 41.604096

###### Entry 3

- **value:** Ex
- **count:** 258
- **percentage:** 8.805461

###### Entry 4

- **value:** Fa
- **count:** 88
- **percentage:** 3.003413

###### Entry 5

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375

###### Entry 6

- **value:** Po
- **count:** 2
- **percentage:** 0.068259

##### interpretation

- 6 observed levels including missing values
- 1 levels occur in fewer than 1% of observations
- 80 observations are missing

#### Entry 26

- **name:** Bsmt Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **category_count_including_missing:** 6
- **most_frequent_category:** TA
- **most_frequent_count:** 2616
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 2616
- **percentage:** 89.283276

###### Entry 2

- **value:** Gd
- **count:** 122
- **percentage:** 4.163823

###### Entry 3

- **value:** Fa
- **count:** 104
- **percentage:** 3.549488

###### Entry 4

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375

###### Entry 5

- **value:** Po
- **count:** 5
- **percentage:** 0.170648

###### Entry 6

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations
- 80 observations are missing

#### Entry 27

- **name:** Bsmt Exposure
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- No
- Mn
- Av
- Gd
- **non_null_count:** 2847
- **missing_count:** 83
- **missing_percentage:** 2.832765
- **category_count_including_missing:** 5
- **most_frequent_category:** No
- **most_frequent_count:** 1906
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 83
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** No
- **count:** 1906
- **percentage:** 65.051195

###### Entry 2

- **value:** Av
- **count:** 418
- **percentage:** 14.266212

###### Entry 3

- **value:** Gd
- **count:** 284
- **percentage:** 9.692833

###### Entry 4

- **value:** Mn
- **count:** 239
- **percentage:** 8.156997

###### Entry 5

- **value:** Not recorded
- **count:** 83
- **percentage:** 2.832765

##### interpretation

- 5 observed levels including missing values
- 83 observations are missing

#### Entry 28

- **name:** BsmtFin Type 1
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ
- **non_null_count:** 2850
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **category_count_including_missing:** 7
- **most_frequent_category:** GLQ
- **most_frequent_count:** 859
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 80
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** GLQ
- **count:** 859
- **percentage:** 29.317406

###### Entry 2

- **value:** Unf
- **count:** 851
- **percentage:** 29.044369

###### Entry 3

- **value:** ALQ
- **count:** 429
- **percentage:** 14.641638

###### Entry 4

- **value:** Rec
- **count:** 288
- **percentage:** 9.829352

###### Entry 5

- **value:** BLQ
- **count:** 269
- **percentage:** 9.180887

###### Entry 6

- **value:** LwQ
- **count:** 154
- **percentage:** 5.255973

###### Entry 7

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375

##### interpretation

- 7 observed levels including missing values
- 80 observations are missing

#### Entry 29

- **name:** BsmtFin Type 2
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ
- **non_null_count:** 2849
- **missing_count:** 81
- **missing_percentage:** 2.764505
- **category_count_including_missing:** 7
- **most_frequent_category:** Unf
- **most_frequent_count:** 2499
- **least_frequent_category:** GLQ
- **least_frequent_count:** 34
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Unf
- **count:** 2499
- **percentage:** 85.290102

###### Entry 2

- **value:** Rec
- **count:** 106
- **percentage:** 3.617747

###### Entry 3

- **value:** LwQ
- **count:** 89
- **percentage:** 3.037543

###### Entry 4

- **value:** Not recorded
- **count:** 81
- **percentage:** 2.764505

###### Entry 5

- **value:** BLQ
- **count:** 68
- **percentage:** 2.320819

###### Entry 6

- **value:** ALQ
- **count:** 53
- **percentage:** 1.808874

###### Entry 7

- **value:** GLQ
- **count:** 34
- **percentage:** 1.16041

##### interpretation

- 7 observed levels including missing values
- one level accounts for at least 80% of observations
- 81 observations are missing

#### Entry 30

- **name:** Heating
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 6
- **most_frequent_category:** GasA
- **most_frequent_count:** 2885
- **least_frequent_category:** Floor
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 5

##### frequency_distribution


###### Entry 1

- **value:** GasA
- **count:** 2885
- **percentage:** 98.464164

###### Entry 2

- **value:** GasW
- **count:** 27
- **percentage:** 0.921502

###### Entry 3

- **value:** Grav
- **count:** 9
- **percentage:** 0.307167

###### Entry 4

- **value:** Wall
- **count:** 6
- **percentage:** 0.204778

###### Entry 5

- **value:** OthW
- **count:** 2
- **percentage:** 0.068259

###### Entry 6

- **value:** Floor
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 5 levels occur in fewer than 1% of observations

#### Entry 31

- **name:** Heating QC
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 5
- **most_frequent_category:** Ex
- **most_frequent_count:** 1495
- **least_frequent_category:** Po
- **least_frequent_count:** 3
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Ex
- **count:** 1495
- **percentage:** 51.023891

###### Entry 2

- **value:** TA
- **count:** 864
- **percentage:** 29.488055

###### Entry 3

- **value:** Gd
- **count:** 476
- **percentage:** 16.245734

###### Entry 4

- **value:** Fa
- **count:** 92
- **percentage:** 3.139932

###### Entry 5

- **value:** Po
- **count:** 3
- **percentage:** 0.102389

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 32

- **name:** Central Air
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 2
- **most_frequent_category:** Y
- **most_frequent_count:** 2734
- **least_frequent_category:** N
- **least_frequent_count:** 196
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Y
- **count:** 2734
- **percentage:** 93.31058

###### Entry 2

- **value:** N
- **count:** 196
- **percentage:** 6.68942

##### interpretation

- 2 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 33

- **name:** Electrical
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- FuseP
- FuseF
- FuseA
- Mix
- SBrkr
- **non_null_count:** 2929
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **category_count_including_missing:** 6
- **most_frequent_category:** SBrkr
- **most_frequent_count:** 2682
- **least_frequent_category:** Mix
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 3

##### frequency_distribution


###### Entry 1

- **value:** SBrkr
- **count:** 2682
- **percentage:** 91.535836

###### Entry 2

- **value:** FuseA
- **count:** 188
- **percentage:** 6.416382

###### Entry 3

- **value:** FuseF
- **count:** 50
- **percentage:** 1.706485

###### Entry 4

- **value:** FuseP
- **count:** 8
- **percentage:** 0.273038

###### Entry 5

- **value:** Not recorded
- **count:** 1
- **percentage:** 0.03413

###### Entry 6

- **value:** Mix
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 1 observations are missing

#### Entry 34

- **name:** Kitchen Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 5
- **most_frequent_category:** TA
- **most_frequent_count:** 1494
- **least_frequent_category:** Po
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 1494
- **percentage:** 50.989761

###### Entry 2

- **value:** Gd
- **count:** 1160
- **percentage:** 39.590444

###### Entry 3

- **value:** Ex
- **count:** 205
- **percentage:** 6.996587

###### Entry 4

- **value:** Fa
- **count:** 70
- **percentage:** 2.389078

###### Entry 5

- **value:** Po
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 5 observed levels including missing values
- 1 levels occur in fewer than 1% of observations

#### Entry 35

- **name:** Functional
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Sal
- Sev
- Maj2
- Maj1
- Mod
- Min2
- Min1
- Typ
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 8
- **most_frequent_category:** Typ
- **most_frequent_count:** 2728
- **least_frequent_category:** Sal
- **least_frequent_count:** 2
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** Typ
- **count:** 2728
- **percentage:** 93.105802

###### Entry 2

- **value:** Min2
- **count:** 70
- **percentage:** 2.389078

###### Entry 3

- **value:** Min1
- **count:** 65
- **percentage:** 2.21843

###### Entry 4

- **value:** Mod
- **count:** 35
- **percentage:** 1.194539

###### Entry 5

- **value:** Maj1
- **count:** 19
- **percentage:** 0.648464

###### Entry 6

- **value:** Maj2
- **count:** 9
- **percentage:** 0.307167

###### Entry 7

- **value:** Sev
- **count:** 2
- **percentage:** 0.068259

###### Entry 8

- **value:** Sal
- **count:** 2
- **percentage:** 0.068259

##### interpretation

- 8 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations

#### Entry 36

- **name:** Fireplace Qu
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 1508
- **missing_count:** 1422
- **missing_percentage:** 48.532423
- **category_count_including_missing:** 6
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 1422
- **least_frequent_category:** Ex
- **least_frequent_count:** 43
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 1422
- **percentage:** 48.532423

###### Entry 2

- **value:** Gd
- **count:** 744
- **percentage:** 25.392491

###### Entry 3

- **value:** TA
- **count:** 600
- **percentage:** 20.477816

###### Entry 4

- **value:** Fa
- **count:** 75
- **percentage:** 2.559727

###### Entry 5

- **value:** Po
- **count:** 46
- **percentage:** 1.569966

###### Entry 6

- **value:** Ex
- **count:** 43
- **percentage:** 1.467577

##### interpretation

- 6 observed levels including missing values
- 1422 observations are missing

#### Entry 37

- **name:** Garage Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2773
- **missing_count:** 157
- **missing_percentage:** 5.358362
- **category_count_including_missing:** 7
- **most_frequent_category:** Attchd
- **most_frequent_count:** 1731
- **least_frequent_category:** CarPort
- **least_frequent_count:** 15
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** Attchd
- **count:** 1731
- **percentage:** 59.078498

###### Entry 2

- **value:** Detchd
- **count:** 782
- **percentage:** 26.68942

###### Entry 3

- **value:** BuiltIn
- **count:** 186
- **percentage:** 6.348123

###### Entry 4

- **value:** Not recorded
- **count:** 157
- **percentage:** 5.358362

###### Entry 5

- **value:** Basment
- **count:** 36
- **percentage:** 1.228669

###### Entry 6

- **value:** 2Types
- **count:** 23
- **percentage:** 0.784983

###### Entry 7

- **value:** CarPort
- **count:** 15
- **percentage:** 0.511945

##### interpretation

- 7 observed levels including missing values
- 2 levels occur in fewer than 1% of observations
- 157 observations are missing

#### Entry 38

- **name:** Garage Finish
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Unf
- RFn
- Fin
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **category_count_including_missing:** 4
- **most_frequent_category:** Unf
- **most_frequent_count:** 1231
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 159
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Unf
- **count:** 1231
- **percentage:** 42.013652

###### Entry 2

- **value:** RFn
- **count:** 812
- **percentage:** 27.713311

###### Entry 3

- **value:** Fin
- **count:** 728
- **percentage:** 24.846416

###### Entry 4

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621

##### interpretation

- 4 observed levels including missing values
- 159 observations are missing

#### Entry 39

- **name:** Garage Qual
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **category_count_including_missing:** 6
- **most_frequent_category:** TA
- **most_frequent_count:** 2615
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **rare_category_count_below_1_percent:** 3

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 2615
- **percentage:** 89.249147

###### Entry 2

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621

###### Entry 3

- **value:** Fa
- **count:** 124
- **percentage:** 4.232082

###### Entry 4

- **value:** Gd
- **count:** 24
- **percentage:** 0.819113

###### Entry 5

- **value:** Po
- **count:** 5
- **percentage:** 0.170648

###### Entry 6

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 159 observations are missing

#### Entry 40

- **name:** Garage Cond
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 2771
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **category_count_including_missing:** 6
- **most_frequent_category:** TA
- **most_frequent_count:** 2665
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **rare_category_count_below_1_percent:** 3

##### frequency_distribution


###### Entry 1

- **value:** TA
- **count:** 2665
- **percentage:** 90.955631

###### Entry 2

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621

###### Entry 3

- **value:** Fa
- **count:** 74
- **percentage:** 2.525597

###### Entry 4

- **value:** Gd
- **count:** 15
- **percentage:** 0.511945

###### Entry 5

- **value:** Po
- **count:** 14
- **percentage:** 0.477816

###### Entry 6

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 3 levels occur in fewer than 1% of observations
- 159 observations are missing

#### Entry 41

- **name:** Paved Drive
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- N
- P
- Y
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 3
- **most_frequent_category:** Y
- **most_frequent_count:** 2652
- **least_frequent_category:** P
- **least_frequent_count:** 62
- **rare_category_count_below_1_percent:** 0

##### frequency_distribution


###### Entry 1

- **value:** Y
- **count:** 2652
- **percentage:** 90.511945

###### Entry 2

- **value:** N
- **count:** 216
- **percentage:** 7.372014

###### Entry 3

- **value:** P
- **count:** 62
- **percentage:** 2.116041

##### interpretation

- 3 observed levels including missing values
- one level accounts for at least 80% of observations

#### Entry 42

- **name:** Pool QC
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- NA
- Fa
- TA
- Gd
- Ex
- **non_null_count:** 13
- **missing_count:** 2917
- **missing_percentage:** 99.556314
- **category_count_including_missing:** 5
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 2917
- **least_frequent_category:** Fa
- **least_frequent_count:** 2
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 2917
- **percentage:** 99.556314

###### Entry 2

- **value:** Ex
- **count:** 4
- **percentage:** 0.136519

###### Entry 3

- **value:** Gd
- **count:** 4
- **percentage:** 0.136519

###### Entry 4

- **value:** TA
- **count:** 3
- **percentage:** 0.102389

###### Entry 5

- **value:** Fa
- **count:** 2
- **percentage:** 0.068259

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations
- 2917 observations are missing

#### Entry 43

- **name:** Fence
- **role:** predictor_candidate
- **measurement_type:** ordinal

##### documented_order

- NA
- MnWw
- GdWo
- MnPrv
- GdPrv
- **non_null_count:** 572
- **missing_count:** 2358
- **missing_percentage:** 80.477816
- **category_count_including_missing:** 5
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 2358
- **least_frequent_category:** MnWw
- **least_frequent_count:** 12
- **rare_category_count_below_1_percent:** 1

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 2358
- **percentage:** 80.477816

###### Entry 2

- **value:** MnPrv
- **count:** 330
- **percentage:** 11.262799

###### Entry 3

- **value:** GdPrv
- **count:** 118
- **percentage:** 4.027304

###### Entry 4

- **value:** GdWo
- **count:** 112
- **percentage:** 3.822526

###### Entry 5

- **value:** MnWw
- **count:** 12
- **percentage:** 0.409556

##### interpretation

- 5 observed levels including missing values
- one level accounts for at least 80% of observations
- 1 levels occur in fewer than 1% of observations
- 2358 observations are missing

#### Entry 44

- **name:** Misc Feature
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 106
- **missing_count:** 2824
- **missing_percentage:** 96.382253
- **category_count_including_missing:** 6
- **most_frequent_category:** Not recorded
- **most_frequent_count:** 2824
- **least_frequent_category:** TenC
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 4

##### frequency_distribution


###### Entry 1

- **value:** Not recorded
- **count:** 2824
- **percentage:** 96.382253

###### Entry 2

- **value:** Shed
- **count:** 95
- **percentage:** 3.242321

###### Entry 3

- **value:** Gar2
- **count:** 5
- **percentage:** 0.170648

###### Entry 4

- **value:** Othr
- **count:** 4
- **percentage:** 0.136519

###### Entry 5

- **value:** Elev
- **count:** 1
- **percentage:** 0.03413

###### Entry 6

- **value:** TenC
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 4 levels occur in fewer than 1% of observations
- 2824 observations are missing

#### Entry 45

- **name:** Sale Type
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 10
- **most_frequent_category:** WD
- **most_frequent_count:** 2536
- **least_frequent_category:** VWD
- **least_frequent_count:** 1
- **rare_category_count_below_1_percent:** 7

##### frequency_distribution


###### Entry 1

- **value:** WD
- **count:** 2536
- **percentage:** 86.552901

###### Entry 2

- **value:** New
- **count:** 239
- **percentage:** 8.156997

###### Entry 3

- **value:** COD
- **count:** 87
- **percentage:** 2.969283

###### Entry 4

- **value:** ConLD
- **count:** 26
- **percentage:** 0.887372

###### Entry 5

- **value:** CWD
- **count:** 12
- **percentage:** 0.409556

###### Entry 6

- **value:** ConLI
- **count:** 9
- **percentage:** 0.307167

###### Entry 7

- **value:** ConLw
- **count:** 8
- **percentage:** 0.273038

###### Entry 8

- **value:** Oth
- **count:** 7
- **percentage:** 0.238908

###### Entry 9

- **value:** Con
- **count:** 5
- **percentage:** 0.170648

###### Entry 10

- **value:** VWD
- **count:** 1
- **percentage:** 0.03413

##### interpretation

- 10 observed levels including missing values
- one level accounts for at least 80% of observations
- 7 levels occur in fewer than 1% of observations

#### Entry 46

- **name:** Sale Condition
- **role:** predictor_candidate
- **measurement_type:** nominal
- **documented_order:** Not recorded
- **non_null_count:** 2930
- **missing_count:** 0
- **missing_percentage:** 0.0
- **category_count_including_missing:** 6
- **most_frequent_category:** Normal
- **most_frequent_count:** 2413
- **least_frequent_category:** AdjLand
- **least_frequent_count:** 12
- **rare_category_count_below_1_percent:** 2

##### frequency_distribution


###### Entry 1

- **value:** Normal
- **count:** 2413
- **percentage:** 82.354949

###### Entry 2

- **value:** Partial
- **count:** 245
- **percentage:** 8.361775

###### Entry 3

- **value:** Abnorml
- **count:** 190
- **percentage:** 6.484642

###### Entry 4

- **value:** Family
- **count:** 46
- **percentage:** 1.569966

###### Entry 5

- **value:** Alloca
- **count:** 24
- **percentage:** 0.819113

###### Entry 6

- **value:** AdjLand
- **count:** 12
- **percentage:** 0.409556

##### interpretation

- 6 observed levels including missing values
- one level accounts for at least 80% of observations
- 2 levels occur in fewer than 1% of observations

### rating_like_variables


#### Entry 1

- **name:** Lot Shape

##### documented_order

- IR3
- IR2
- IR1
- Reg

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** IR3
- **count:** 16
- **percentage:** 0.546075

###### Entry 2

- **value:** IR2
- **count:** 76
- **percentage:** 2.593857

###### Entry 3

- **value:** IR1
- **count:** 979
- **percentage:** 33.412969

###### Entry 4

- **value:** Reg
- **count:** 1859
- **percentage:** 63.447099
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 2

- **name:** Utilities

##### documented_order

- ELO
- NoSeWa
- NoSewr
- AllPub

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** NoSeWa
- **count:** 1
- **percentage:** 0.03413

###### Entry 2

- **value:** NoSewr
- **count:** 2
- **percentage:** 0.068259

###### Entry 3

- **value:** AllPub
- **count:** 2927
- **percentage:** 99.897611
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 3

- **name:** Land Slope

##### documented_order

- Gtl
- Mod
- Sev

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Gtl
- **count:** 2789
- **percentage:** 95.187713

###### Entry 2

- **value:** Mod
- **count:** 125
- **percentage:** 4.266212

###### Entry 3

- **value:** Sev
- **count:** 16
- **percentage:** 0.546075
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 4

- **name:** Overall Qual

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** 1
- **count:** 4
- **percentage:** 0.136519

###### Entry 2

- **value:** 2
- **count:** 13
- **percentage:** 0.443686

###### Entry 3

- **value:** 3
- **count:** 40
- **percentage:** 1.365188

###### Entry 4

- **value:** 4
- **count:** 226
- **percentage:** 7.713311

###### Entry 5

- **value:** 5
- **count:** 825
- **percentage:** 28.156997

###### Entry 6

- **value:** 6
- **count:** 732
- **percentage:** 24.982935

###### Entry 7

- **value:** 7
- **count:** 602
- **percentage:** 20.546075

###### Entry 8

- **value:** 8
- **count:** 350
- **percentage:** 11.945392

###### Entry 9

- **value:** 9
- **count:** 107
- **percentage:** 3.651877

###### Entry 10

- **value:** 10
- **count:** 31
- **percentage:** 1.05802
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 5

- **name:** Overall Cond

##### documented_order

- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** 1
- **count:** 7
- **percentage:** 0.238908

###### Entry 2

- **value:** 2
- **count:** 10
- **percentage:** 0.341297

###### Entry 3

- **value:** 3
- **count:** 50
- **percentage:** 1.706485

###### Entry 4

- **value:** 4
- **count:** 101
- **percentage:** 3.447099

###### Entry 5

- **value:** 5
- **count:** 1654
- **percentage:** 56.450512

###### Entry 6

- **value:** 6
- **count:** 533
- **percentage:** 18.191126

###### Entry 7

- **value:** 7
- **count:** 390
- **percentage:** 13.31058

###### Entry 8

- **value:** 8
- **count:** 144
- **percentage:** 4.914676

###### Entry 9

- **value:** 9
- **count:** 41
- **percentage:** 1.399317
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 6

- **name:** Exter Qual

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Fa
- **count:** 35
- **percentage:** 1.194539

###### Entry 2

- **value:** TA
- **count:** 1799
- **percentage:** 61.399317

###### Entry 3

- **value:** Gd
- **count:** 989
- **percentage:** 33.754266

###### Entry 4

- **value:** Ex
- **count:** 107
- **percentage:** 3.651877
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 7

- **name:** Exter Cond

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 3
- **percentage:** 0.102389

###### Entry 2

- **value:** Fa
- **count:** 67
- **percentage:** 2.286689

###### Entry 3

- **value:** TA
- **count:** 2549
- **percentage:** 86.996587

###### Entry 4

- **value:** Gd
- **count:** 299
- **percentage:** 10.204778

###### Entry 5

- **value:** Ex
- **count:** 12
- **percentage:** 0.409556
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 8

- **name:** Bsmt Qual

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 2
- **percentage:** 0.068259

###### Entry 2

- **value:** Fa
- **count:** 88
- **percentage:** 3.003413

###### Entry 3

- **value:** TA
- **count:** 1283
- **percentage:** 43.788396

###### Entry 4

- **value:** Gd
- **count:** 1219
- **percentage:** 41.604096

###### Entry 5

- **value:** Ex
- **count:** 258
- **percentage:** 8.805461

###### Entry 6

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 9

- **name:** Bsmt Cond

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 5
- **percentage:** 0.170648

###### Entry 2

- **value:** Fa
- **count:** 104
- **percentage:** 3.549488

###### Entry 3

- **value:** TA
- **count:** 2616
- **percentage:** 89.283276

###### Entry 4

- **value:** Gd
- **count:** 122
- **percentage:** 4.163823

###### Entry 5

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

###### Entry 6

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 10

- **name:** Bsmt Exposure

##### documented_order

- No
- Mn
- Av
- Gd

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** No
- **count:** 1906
- **percentage:** 65.051195

###### Entry 2

- **value:** Mn
- **count:** 239
- **percentage:** 8.156997

###### Entry 3

- **value:** Av
- **count:** 418
- **percentage:** 14.266212

###### Entry 4

- **value:** Gd
- **count:** 284
- **percentage:** 9.692833

###### Entry 5

- **value:** Not recorded
- **count:** 83
- **percentage:** 2.832765
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 11

- **name:** BsmtFin Type 1

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Unf
- **count:** 851
- **percentage:** 29.044369

###### Entry 2

- **value:** LwQ
- **count:** 154
- **percentage:** 5.255973

###### Entry 3

- **value:** Rec
- **count:** 288
- **percentage:** 9.829352

###### Entry 4

- **value:** BLQ
- **count:** 269
- **percentage:** 9.180887

###### Entry 5

- **value:** ALQ
- **count:** 429
- **percentage:** 14.641638

###### Entry 6

- **value:** GLQ
- **count:** 859
- **percentage:** 29.317406

###### Entry 7

- **value:** Not recorded
- **count:** 80
- **percentage:** 2.730375
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 12

- **name:** BsmtFin Type 2

##### documented_order

- Unf
- LwQ
- Rec
- BLQ
- ALQ
- GLQ

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Unf
- **count:** 2499
- **percentage:** 85.290102

###### Entry 2

- **value:** LwQ
- **count:** 89
- **percentage:** 3.037543

###### Entry 3

- **value:** Rec
- **count:** 106
- **percentage:** 3.617747

###### Entry 4

- **value:** BLQ
- **count:** 68
- **percentage:** 2.320819

###### Entry 5

- **value:** ALQ
- **count:** 53
- **percentage:** 1.808874

###### Entry 6

- **value:** GLQ
- **count:** 34
- **percentage:** 1.16041

###### Entry 7

- **value:** Not recorded
- **count:** 81
- **percentage:** 2.764505
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 13

- **name:** Heating QC

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 3
- **percentage:** 0.102389

###### Entry 2

- **value:** Fa
- **count:** 92
- **percentage:** 3.139932

###### Entry 3

- **value:** TA
- **count:** 864
- **percentage:** 29.488055

###### Entry 4

- **value:** Gd
- **count:** 476
- **percentage:** 16.245734

###### Entry 5

- **value:** Ex
- **count:** 1495
- **percentage:** 51.023891
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 14

- **name:** Electrical

##### documented_order

- FuseP
- FuseF
- FuseA
- Mix
- SBrkr

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** FuseP
- **count:** 8
- **percentage:** 0.273038

###### Entry 2

- **value:** FuseF
- **count:** 50
- **percentage:** 1.706485

###### Entry 3

- **value:** FuseA
- **count:** 188
- **percentage:** 6.416382

###### Entry 4

- **value:** Mix
- **count:** 1
- **percentage:** 0.03413

###### Entry 5

- **value:** SBrkr
- **count:** 2682
- **percentage:** 91.535836

###### Entry 6

- **value:** Not recorded
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 15

- **name:** Kitchen Qual

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 1
- **percentage:** 0.03413

###### Entry 2

- **value:** Fa
- **count:** 70
- **percentage:** 2.389078

###### Entry 3

- **value:** TA
- **count:** 1494
- **percentage:** 50.989761

###### Entry 4

- **value:** Gd
- **count:** 1160
- **percentage:** 39.590444

###### Entry 5

- **value:** Ex
- **count:** 205
- **percentage:** 6.996587
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 16

- **name:** Functional

##### documented_order

- Sal
- Sev
- Maj2
- Maj1
- Mod
- Min2
- Min1
- Typ

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Sal
- **count:** 2
- **percentage:** 0.068259

###### Entry 2

- **value:** Sev
- **count:** 2
- **percentage:** 0.068259

###### Entry 3

- **value:** Maj2
- **count:** 9
- **percentage:** 0.307167

###### Entry 4

- **value:** Maj1
- **count:** 19
- **percentage:** 0.648464

###### Entry 5

- **value:** Mod
- **count:** 35
- **percentage:** 1.194539

###### Entry 6

- **value:** Min2
- **count:** 70
- **percentage:** 2.389078

###### Entry 7

- **value:** Min1
- **count:** 65
- **percentage:** 2.21843

###### Entry 8

- **value:** Typ
- **count:** 2728
- **percentage:** 93.105802
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 17

- **name:** Fireplace Qu

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 46
- **percentage:** 1.569966

###### Entry 2

- **value:** Fa
- **count:** 75
- **percentage:** 2.559727

###### Entry 3

- **value:** TA
- **count:** 600
- **percentage:** 20.477816

###### Entry 4

- **value:** Gd
- **count:** 744
- **percentage:** 25.392491

###### Entry 5

- **value:** Ex
- **count:** 43
- **percentage:** 1.467577

###### Entry 6

- **value:** Not recorded
- **count:** 1422
- **percentage:** 48.532423
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 18

- **name:** Garage Finish

##### documented_order

- Unf
- RFn
- Fin

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Unf
- **count:** 1231
- **percentage:** 42.013652

###### Entry 2

- **value:** RFn
- **count:** 812
- **percentage:** 27.713311

###### Entry 3

- **value:** Fin
- **count:** 728
- **percentage:** 24.846416

###### Entry 4

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 19

- **name:** Garage Qual

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 5
- **percentage:** 0.170648

###### Entry 2

- **value:** Fa
- **count:** 124
- **percentage:** 4.232082

###### Entry 3

- **value:** TA
- **count:** 2615
- **percentage:** 89.249147

###### Entry 4

- **value:** Gd
- **count:** 24
- **percentage:** 0.819113

###### Entry 5

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

###### Entry 6

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 20

- **name:** Garage Cond

##### documented_order

- Po
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Po
- **count:** 14
- **percentage:** 0.477816

###### Entry 2

- **value:** Fa
- **count:** 74
- **percentage:** 2.525597

###### Entry 3

- **value:** TA
- **count:** 2665
- **percentage:** 90.955631

###### Entry 4

- **value:** Gd
- **count:** 15
- **percentage:** 0.511945

###### Entry 5

- **value:** Ex
- **count:** 3
- **percentage:** 0.102389

###### Entry 6

- **value:** Not recorded
- **count:** 159
- **percentage:** 5.426621
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 21

- **name:** Paved Drive

##### documented_order

- N
- P
- Y

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** N
- **count:** 216
- **percentage:** 7.372014

###### Entry 2

- **value:** P
- **count:** 62
- **percentage:** 2.116041

###### Entry 3

- **value:** Y
- **count:** 2652
- **percentage:** 90.511945
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 22

- **name:** Pool QC

##### documented_order

- NA
- Fa
- TA
- Gd
- Ex

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** Fa
- **count:** 2
- **percentage:** 0.068259

###### Entry 2

- **value:** TA
- **count:** 3
- **percentage:** 0.102389

###### Entry 3

- **value:** Gd
- **count:** 4
- **percentage:** 0.136519

###### Entry 4

- **value:** Ex
- **count:** 4
- **percentage:** 0.136519

###### Entry 5

- **value:** Not recorded
- **count:** 2917
- **percentage:** 99.556314
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

#### Entry 23

- **name:** Fence

##### documented_order

- NA
- MnWw
- GdWo
- MnPrv
- GdPrv

##### observed_frequency_in_documented_order


###### Entry 1

- **value:** MnWw
- **count:** 12
- **percentage:** 0.409556

###### Entry 2

- **value:** GdWo
- **count:** 112
- **percentage:** 3.822526

###### Entry 3

- **value:** MnPrv
- **count:** 330
- **percentage:** 11.262799

###### Entry 4

- **value:** GdPrv
- **count:** 118
- **percentage:** 4.027304

###### Entry 5

- **value:** Not recorded
- **count:** 2358
- **percentage:** 80.477816
- **interpretation:** Observed frequencies are displayed in the authoritative documented order; missing values remain separate and no numeric score was assigned.

### discrete_value_analysis


#### Entry 1

- **name:** MS SubClass
- **semantic_classification:** code
- **documented_measurement_type:** nominal
- **minimum:** 20
- **maximum:** 190

##### missing_integer_values_between_min_and_max

- 21
- 22
- 23
- 24
- 25
- 26
- 27
- 28
- 29
- 31
- 32
- 33
- 34
- 35
- 36
- 37
- 38
- 39
- 41
- 42
- 43
- 44
- 46
- 47
- 48
- 49
- 51
- 52
- 53
- 54
- 55
- 56
- 57
- 58
- 59
- 61
- 62
- 63
- 64
- 65
- 66
- 67
- 68
- 69
- 71
- 72
- 73
- 74
- 76
- 77
- 78
- 79
- 81
- 82
- 83
- 84
- 86
- 87
- 88
- 89
- 91
- 92
- 93
- 94
- 95
- 96
- 97
- 98
- 99
- 100
- 101
- 102
- 103
- 104
- 105
- 106
- 107
- 108
- 109
- 110
- 111
- 112
- 113
- 114
- 115
- 116
- 117
- 118
- 119
- 121
- 122
- 123
- 124
- 125
- 126
- 127
- 128
- 129
- 130
- 131
- 132
- 133
- 134
- 135
- 136
- 137
- 138
- 139
- 140
- 141
- 142
- 143
- 144
- 145
- 146
- 147
- 148
- 149
- 151
- 152
- 153
- 154
- 155
- 156
- 157
- 158
- 159
- 161
- 162
- 163
- 164
- 165
- 166
- 167
- 168
- 169
- 170
- 171
- 172
- 173
- 174
- 175
- 176
- 177
- 178
- 179
- 181
- 182
- 183
- 184
- 185
- 186
- 187
- 188
- 189
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 20
- **count:** 1079
- **percentage:** 36.825939

###### Entry 2

- **value:** 60
- **count:** 575
- **percentage:** 19.624573

###### Entry 3

- **value:** 50
- **count:** 287
- **percentage:** 9.795222

###### Entry 4

- **value:** 120
- **count:** 192
- **percentage:** 6.552901

###### Entry 5

- **value:** 30
- **count:** 139
- **percentage:** 4.744027

###### Entry 6

- **value:** 160
- **count:** 129
- **percentage:** 4.40273

###### Entry 7

- **value:** 70
- **count:** 128
- **percentage:** 4.368601

###### Entry 8

- **value:** 80
- **count:** 118
- **percentage:** 4.027304

###### Entry 9

- **value:** 90
- **count:** 109
- **percentage:** 3.720137

###### Entry 10

- **value:** 190
- **count:** 61
- **percentage:** 2.081911

###### Entry 11

- **value:** 85
- **count:** 48
- **percentage:** 1.638225

###### Entry 12

- **value:** 75
- **count:** 23
- **percentage:** 0.784983

###### Entry 13

- **value:** 45
- **count:** 18
- **percentage:** 0.614334

###### Entry 14

- **value:** 180
- **count:** 17
- **percentage:** 0.580205

###### Entry 15

- **value:** 40
- **count:** 6
- **percentage:** 0.204778

###### Entry 16

- **value:** 150
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 2

- **name:** Overall Qual
- **semantic_classification:** rating
- **documented_measurement_type:** ordinal
- **minimum:** 1
- **maximum:** 10

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 5
- **count:** 825
- **percentage:** 28.156997

###### Entry 2

- **value:** 6
- **count:** 732
- **percentage:** 24.982935

###### Entry 3

- **value:** 7
- **count:** 602
- **percentage:** 20.546075

###### Entry 4

- **value:** 8
- **count:** 350
- **percentage:** 11.945392

###### Entry 5

- **value:** 4
- **count:** 226
- **percentage:** 7.713311

###### Entry 6

- **value:** 9
- **count:** 107
- **percentage:** 3.651877

###### Entry 7

- **value:** 3
- **count:** 40
- **percentage:** 1.365188

###### Entry 8

- **value:** 10
- **count:** 31
- **percentage:** 1.05802

###### Entry 9

- **value:** 2
- **count:** 13
- **percentage:** 0.443686

###### Entry 10

- **value:** 1
- **count:** 4
- **percentage:** 0.136519
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 3

- **name:** Overall Cond
- **semantic_classification:** rating
- **documented_measurement_type:** ordinal
- **minimum:** 1
- **maximum:** 9

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 5
- **count:** 1654
- **percentage:** 56.450512

###### Entry 2

- **value:** 6
- **count:** 533
- **percentage:** 18.191126

###### Entry 3

- **value:** 7
- **count:** 390
- **percentage:** 13.31058

###### Entry 4

- **value:** 8
- **count:** 144
- **percentage:** 4.914676

###### Entry 5

- **value:** 4
- **count:** 101
- **percentage:** 3.447099

###### Entry 6

- **value:** 3
- **count:** 50
- **percentage:** 1.706485

###### Entry 7

- **value:** 9
- **count:** 41
- **percentage:** 1.399317

###### Entry 8

- **value:** 2
- **count:** 10
- **percentage:** 0.341297

###### Entry 9

- **value:** 1
- **count:** 7
- **percentage:** 0.238908
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 4

- **name:** Bsmt Full Bath
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0.0
- **maximum:** 3.0

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 0.0
- **count:** 1707
- **percentage:** 58.259386

###### Entry 2

- **value:** 1.0
- **count:** 1181
- **percentage:** 40.307167

###### Entry 3

- **value:** 2.0
- **count:** 38
- **percentage:** 1.296928

###### Entry 4

- **value:** 3.0
- **count:** 2
- **percentage:** 0.068259

###### Entry 5

- **value:** Not recorded
- **count:** 2
- **percentage:** 0.068259
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 5

- **name:** Bsmt Half Bath
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0.0
- **maximum:** 2.0

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 0.0
- **count:** 2753
- **percentage:** 93.959044

###### Entry 2

- **value:** 1.0
- **count:** 171
- **percentage:** 5.836177

###### Entry 3

- **value:** 2.0
- **count:** 4
- **percentage:** 0.136519

###### Entry 4

- **value:** Not recorded
- **count:** 2
- **percentage:** 0.068259
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 6

- **name:** Full Bath
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0
- **maximum:** 4

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 2
- **count:** 1532
- **percentage:** 52.286689

###### Entry 2

- **value:** 1
- **count:** 1318
- **percentage:** 44.982935

###### Entry 3

- **value:** 3
- **count:** 64
- **percentage:** 2.1843

###### Entry 4

- **value:** 0
- **count:** 12
- **percentage:** 0.409556

###### Entry 5

- **value:** 4
- **count:** 4
- **percentage:** 0.136519
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 7

- **name:** Half Bath
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0
- **maximum:** 2

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 0
- **count:** 1843
- **percentage:** 62.901024

###### Entry 2

- **value:** 1
- **count:** 1062
- **percentage:** 36.245734

###### Entry 3

- **value:** 2
- **count:** 25
- **percentage:** 0.853242
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 8

- **name:** Bedroom AbvGr
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0
- **maximum:** 8

##### missing_integer_values_between_min_and_max

- 7
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 3
- **count:** 1597
- **percentage:** 54.505119

###### Entry 2

- **value:** 2
- **count:** 743
- **percentage:** 25.358362

###### Entry 3

- **value:** 4
- **count:** 400
- **percentage:** 13.651877

###### Entry 4

- **value:** 1
- **count:** 112
- **percentage:** 3.822526

###### Entry 5

- **value:** 5
- **count:** 48
- **percentage:** 1.638225

###### Entry 6

- **value:** 6
- **count:** 21
- **percentage:** 0.716724

###### Entry 7

- **value:** 0
- **count:** 8
- **percentage:** 0.273038

###### Entry 8

- **value:** 8
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 9

- **name:** Kitchen AbvGr
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0
- **maximum:** 3

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 1
- **count:** 2796
- **percentage:** 95.426621

###### Entry 2

- **value:** 2
- **count:** 129
- **percentage:** 4.40273

###### Entry 3

- **value:** 0
- **count:** 3
- **percentage:** 0.102389

###### Entry 4

- **value:** 3
- **count:** 2
- **percentage:** 0.068259
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 10

- **name:** TotRms AbvGrd
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 2
- **maximum:** 15

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 6
- **count:** 844
- **percentage:** 28.805461

###### Entry 2

- **value:** 7
- **count:** 649
- **percentage:** 22.150171

###### Entry 3

- **value:** 5
- **count:** 586
- **percentage:** 20.0

###### Entry 4

- **value:** 8
- **count:** 347
- **percentage:** 11.843003

###### Entry 5

- **value:** 4
- **count:** 203
- **percentage:** 6.928328

###### Entry 6

- **value:** 9
- **count:** 143
- **percentage:** 4.880546

###### Entry 7

- **value:** 10
- **count:** 80
- **percentage:** 2.730375

###### Entry 8

- **value:** 11
- **count:** 32
- **percentage:** 1.09215

###### Entry 9

- **value:** 3
- **count:** 26
- **percentage:** 0.887372

###### Entry 10

- **value:** 12
- **count:** 16
- **percentage:** 0.546075

###### Entry 11

- **value:** 13
- **count:** 1
- **percentage:** 0.03413

###### Entry 12

- **value:** 2
- **count:** 1
- **percentage:** 0.03413

###### Entry 13

- **value:** 15
- **count:** 1
- **percentage:** 0.03413

###### Entry 14

- **value:** 14
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 11

- **name:** Fireplaces
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0
- **maximum:** 4

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 0
- **count:** 1422
- **percentage:** 48.532423

###### Entry 2

- **value:** 1
- **count:** 1274
- **percentage:** 43.481229

###### Entry 3

- **value:** 2
- **count:** 221
- **percentage:** 7.542662

###### Entry 4

- **value:** 3
- **count:** 12
- **percentage:** 0.409556

###### Entry 5

- **value:** 4
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 12

- **name:** Garage Cars
- **semantic_classification:** count
- **documented_measurement_type:** discrete
- **minimum:** 0.0
- **maximum:** 5.0

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 2.0
- **count:** 1603
- **percentage:** 54.709898

###### Entry 2

- **value:** 1.0
- **count:** 778
- **percentage:** 26.552901

###### Entry 3

- **value:** 3.0
- **count:** 374
- **percentage:** 12.764505

###### Entry 4

- **value:** 0.0
- **count:** 157
- **percentage:** 5.358362

###### Entry 5

- **value:** 4.0
- **count:** 16
- **percentage:** 0.546075

###### Entry 6

- **value:** 5.0
- **count:** 1
- **percentage:** 0.03413

###### Entry 7

- **value:** Not recorded
- **count:** 1
- **percentage:** 0.03413
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 13

- **name:** Mo Sold
- **semantic_classification:** month
- **documented_measurement_type:** discrete
- **minimum:** 1
- **maximum:** 12

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** 0

##### frequency_distribution


###### Entry 1

- **value:** 6
- **count:** 505
- **percentage:** 17.235495

###### Entry 2

- **value:** 7
- **count:** 449
- **percentage:** 15.324232

###### Entry 3

- **value:** 5
- **count:** 395
- **percentage:** 13.481229

###### Entry 4

- **value:** 4
- **count:** 279
- **percentage:** 9.522184

###### Entry 5

- **value:** 8
- **count:** 233
- **percentage:** 7.952218

###### Entry 6

- **value:** 3
- **count:** 232
- **percentage:** 7.918089

###### Entry 7

- **value:** 10
- **count:** 173
- **percentage:** 5.904437

###### Entry 8

- **value:** 9
- **count:** 161
- **percentage:** 5.494881

###### Entry 9

- **value:** 11
- **count:** 143
- **percentage:** 4.880546

###### Entry 10

- **value:** 2
- **count:** 133
- **percentage:** 4.539249

###### Entry 11

- **value:** 1
- **count:** 123
- **percentage:** 4.197952

###### Entry 12

- **value:** 12
- **count:** 104
- **percentage:** 3.549488
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

#### Entry 14

- **name:** Yr Sold
- **semantic_classification:** year
- **documented_measurement_type:** discrete
- **minimum:** 2006
- **maximum:** 2010

##### missing_integer_values_between_min_and_max

- None recorded
- **invalid_month_count:** Not recorded

##### frequency_distribution


###### Entry 1

- **value:** 2007
- **count:** 694
- **percentage:** 23.686007

###### Entry 2

- **value:** 2009
- **count:** 648
- **percentage:** 22.116041

###### Entry 3

- **value:** 2006
- **count:** 625
- **percentage:** 21.331058

###### Entry 4

- **value:** 2008
- **count:** 622
- **percentage:** 21.228669

###### Entry 5

- **value:** 2010
- **count:** 341
- **percentage:** 11.638225
- **interpretation:** All observed values and frequencies were printed; semantic class is documented and sequence gaps are recorded without treating them as errors.

### missingness_profile


#### Entry 1

- **name:** Order
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 2930
- **interpretation:** No missing observations detected.

#### Entry 2

- **name:** PID
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 2930
- **interpretation:** No missing observations detected.

#### Entry 3

- **name:** MS SubClass
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 16
- **interpretation:** No missing observations detected.

#### Entry 4

- **name:** MS Zoning
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 7
- **interpretation:** No missing observations detected.

#### Entry 5

- **name:** Lot Frontage
- **missing_count:** 490
- **missing_percentage:** 16.723549
- **non_missing_count:** 2440
- **unique_count_including_missing:** 129
- **interpretation:** 490 observations are missing; meaning and handling require domain review.

#### Entry 6

- **name:** Lot Area
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 1960
- **interpretation:** No missing observations detected.

#### Entry 7

- **name:** Street
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 2
- **interpretation:** No missing observations detected.

#### Entry 8

- **name:** Alley
- **missing_count:** 2732
- **missing_percentage:** 93.242321
- **non_missing_count:** 198
- **unique_count_including_missing:** 3
- **interpretation:** 2732 observations are missing; meaning and handling require domain review.

#### Entry 9

- **name:** Lot Shape
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 4
- **interpretation:** No missing observations detected.

#### Entry 10

- **name:** Land Contour
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 4
- **interpretation:** No missing observations detected.

#### Entry 11

- **name:** Utilities
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 3
- **interpretation:** No missing observations detected.

#### Entry 12

- **name:** Lot Config
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 13

- **name:** Land Slope
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 3
- **interpretation:** No missing observations detected.

#### Entry 14

- **name:** Neighborhood
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 28
- **interpretation:** No missing observations detected.

#### Entry 15

- **name:** Condition 1
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 9
- **interpretation:** No missing observations detected.

#### Entry 16

- **name:** Condition 2
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 8
- **interpretation:** No missing observations detected.

#### Entry 17

- **name:** Bldg Type
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 18

- **name:** House Style
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 8
- **interpretation:** No missing observations detected.

#### Entry 19

- **name:** Overall Qual
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 10
- **interpretation:** No missing observations detected.

#### Entry 20

- **name:** Overall Cond
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 9
- **interpretation:** No missing observations detected.

#### Entry 21

- **name:** Year Built
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 118
- **interpretation:** No missing observations detected.

#### Entry 22

- **name:** Year Remod/Add
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 61
- **interpretation:** No missing observations detected.

#### Entry 23

- **name:** Roof Style
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 6
- **interpretation:** No missing observations detected.

#### Entry 24

- **name:** Roof Matl
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 8
- **interpretation:** No missing observations detected.

#### Entry 25

- **name:** Exterior 1st
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 16
- **interpretation:** No missing observations detected.

#### Entry 26

- **name:** Exterior 2nd
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 17
- **interpretation:** No missing observations detected.

#### Entry 27

- **name:** Mas Vnr Type
- **missing_count:** 1775
- **missing_percentage:** 60.580205
- **non_missing_count:** 1155
- **unique_count_including_missing:** 5
- **interpretation:** 1775 observations are missing; meaning and handling require domain review.

#### Entry 28

- **name:** Mas Vnr Area
- **missing_count:** 23
- **missing_percentage:** 0.784983
- **non_missing_count:** 2907
- **unique_count_including_missing:** 446
- **interpretation:** 23 observations are missing; meaning and handling require domain review.

#### Entry 29

- **name:** Exter Qual
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 4
- **interpretation:** No missing observations detected.

#### Entry 30

- **name:** Exter Cond
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 31

- **name:** Foundation
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 6
- **interpretation:** No missing observations detected.

#### Entry 32

- **name:** Bsmt Qual
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **non_missing_count:** 2850
- **unique_count_including_missing:** 6
- **interpretation:** 80 observations are missing; meaning and handling require domain review.

#### Entry 33

- **name:** Bsmt Cond
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **non_missing_count:** 2850
- **unique_count_including_missing:** 6
- **interpretation:** 80 observations are missing; meaning and handling require domain review.

#### Entry 34

- **name:** Bsmt Exposure
- **missing_count:** 83
- **missing_percentage:** 2.832765
- **non_missing_count:** 2847
- **unique_count_including_missing:** 5
- **interpretation:** 83 observations are missing; meaning and handling require domain review.

#### Entry 35

- **name:** BsmtFin Type 1
- **missing_count:** 80
- **missing_percentage:** 2.730375
- **non_missing_count:** 2850
- **unique_count_including_missing:** 7
- **interpretation:** 80 observations are missing; meaning and handling require domain review.

#### Entry 36

- **name:** BsmtFin SF 1
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 996
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 37

- **name:** BsmtFin Type 2
- **missing_count:** 81
- **missing_percentage:** 2.764505
- **non_missing_count:** 2849
- **unique_count_including_missing:** 7
- **interpretation:** 81 observations are missing; meaning and handling require domain review.

#### Entry 38

- **name:** BsmtFin SF 2
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 275
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 39

- **name:** Bsmt Unf SF
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 1138
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 40

- **name:** Total Bsmt SF
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 1059
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 41

- **name:** Heating
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 6
- **interpretation:** No missing observations detected.

#### Entry 42

- **name:** Heating QC
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 43

- **name:** Central Air
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 2
- **interpretation:** No missing observations detected.

#### Entry 44

- **name:** Electrical
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 6
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 45

- **name:** 1st Flr SF
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 1083
- **interpretation:** No missing observations detected.

#### Entry 46

- **name:** 2nd Flr SF
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 635
- **interpretation:** No missing observations detected.

#### Entry 47

- **name:** Low Qual Fin SF
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 36
- **interpretation:** No missing observations detected.

#### Entry 48

- **name:** Gr Liv Area
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 1292
- **interpretation:** No missing observations detected.

#### Entry 49

- **name:** Bsmt Full Bath
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **non_missing_count:** 2928
- **unique_count_including_missing:** 5
- **interpretation:** 2 observations are missing; meaning and handling require domain review.

#### Entry 50

- **name:** Bsmt Half Bath
- **missing_count:** 2
- **missing_percentage:** 0.068259
- **non_missing_count:** 2928
- **unique_count_including_missing:** 4
- **interpretation:** 2 observations are missing; meaning and handling require domain review.

#### Entry 51

- **name:** Full Bath
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 52

- **name:** Half Bath
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 3
- **interpretation:** No missing observations detected.

#### Entry 53

- **name:** Bedroom AbvGr
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 8
- **interpretation:** No missing observations detected.

#### Entry 54

- **name:** Kitchen AbvGr
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 4
- **interpretation:** No missing observations detected.

#### Entry 55

- **name:** Kitchen Qual
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 56

- **name:** TotRms AbvGrd
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 14
- **interpretation:** No missing observations detected.

#### Entry 57

- **name:** Functional
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 8
- **interpretation:** No missing observations detected.

#### Entry 58

- **name:** Fireplaces
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 59

- **name:** Fireplace Qu
- **missing_count:** 1422
- **missing_percentage:** 48.532423
- **non_missing_count:** 1508
- **unique_count_including_missing:** 6
- **interpretation:** 1422 observations are missing; meaning and handling require domain review.

#### Entry 60

- **name:** Garage Type
- **missing_count:** 157
- **missing_percentage:** 5.358362
- **non_missing_count:** 2773
- **unique_count_including_missing:** 7
- **interpretation:** 157 observations are missing; meaning and handling require domain review.

#### Entry 61

- **name:** Garage Yr Blt
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **non_missing_count:** 2771
- **unique_count_including_missing:** 104
- **interpretation:** 159 observations are missing; meaning and handling require domain review.

#### Entry 62

- **name:** Garage Finish
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **non_missing_count:** 2771
- **unique_count_including_missing:** 4
- **interpretation:** 159 observations are missing; meaning and handling require domain review.

#### Entry 63

- **name:** Garage Cars
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 7
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 64

- **name:** Garage Area
- **missing_count:** 1
- **missing_percentage:** 0.03413
- **non_missing_count:** 2929
- **unique_count_including_missing:** 604
- **interpretation:** 1 observations are missing; meaning and handling require domain review.

#### Entry 65

- **name:** Garage Qual
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **non_missing_count:** 2771
- **unique_count_including_missing:** 6
- **interpretation:** 159 observations are missing; meaning and handling require domain review.

#### Entry 66

- **name:** Garage Cond
- **missing_count:** 159
- **missing_percentage:** 5.426621
- **non_missing_count:** 2771
- **unique_count_including_missing:** 6
- **interpretation:** 159 observations are missing; meaning and handling require domain review.

#### Entry 67

- **name:** Paved Drive
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 3
- **interpretation:** No missing observations detected.

#### Entry 68

- **name:** Wood Deck SF
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 380
- **interpretation:** No missing observations detected.

#### Entry 69

- **name:** Open Porch SF
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 252
- **interpretation:** No missing observations detected.

#### Entry 70

- **name:** Enclosed Porch
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 183
- **interpretation:** No missing observations detected.

#### Entry 71

- **name:** 3Ssn Porch
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 31
- **interpretation:** No missing observations detected.

#### Entry 72

- **name:** Screen Porch
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 121
- **interpretation:** No missing observations detected.

#### Entry 73

- **name:** Pool Area
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 14
- **interpretation:** No missing observations detected.

#### Entry 74

- **name:** Pool QC
- **missing_count:** 2917
- **missing_percentage:** 99.556314
- **non_missing_count:** 13
- **unique_count_including_missing:** 5
- **interpretation:** 2917 observations are missing; meaning and handling require domain review.

#### Entry 75

- **name:** Fence
- **missing_count:** 2358
- **missing_percentage:** 80.477816
- **non_missing_count:** 572
- **unique_count_including_missing:** 5
- **interpretation:** 2358 observations are missing; meaning and handling require domain review.

#### Entry 76

- **name:** Misc Feature
- **missing_count:** 2824
- **missing_percentage:** 96.382253
- **non_missing_count:** 106
- **unique_count_including_missing:** 6
- **interpretation:** 2824 observations are missing; meaning and handling require domain review.

#### Entry 77

- **name:** Misc Val
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 38
- **interpretation:** No missing observations detected.

#### Entry 78

- **name:** Mo Sold
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 12
- **interpretation:** No missing observations detected.

#### Entry 79

- **name:** Yr Sold
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 5
- **interpretation:** No missing observations detected.

#### Entry 80

- **name:** Sale Type
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 10
- **interpretation:** No missing observations detected.

#### Entry 81

- **name:** Sale Condition
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 6
- **interpretation:** No missing observations detected.

#### Entry 82

- **name:** SalePrice
- **missing_count:** 0
- **missing_percentage:** 0.0
- **non_missing_count:** 2930
- **unique_count_including_missing:** 1032
- **interpretation:** No missing observations detected.

### target_profile

- **target:** SalePrice
- **role:** target
- **measurement_type:** continuous
- **count:** 2930
- **missing_count:** 0
- **unique_count:** 1032
- **minimum:** 12789
- **p01:** 61756.07
- **p05:** 87500.0
- **q1:** 129500.0
- **median:** 160000.0
- **q3:** 213500.0
- **p95:** 335000.0
- **p99:** 456666.37
- **maximum:** 755000
- **mean:** 180796.060068
- **std:** 79886.692357
- **iqr:** 84000.0
- **skewness:** 1.7435
- **repeated_value_count:** 1898
- **iqr_lower_fence:** 3500.0
- **iqr_upper_fence:** 339500.0
- **iqr_review_flag_count:** 137

#### lowest_and_highest_observations


##### Entry 1

- **Order:** 182
- **PID:** 902207130
- **SalePrice:** 12789
- **Overall Qual:** 2
- **Gr Liv Area:** 832

##### Entry 2

- **Order:** 1554
- **PID:** 910251050
- **SalePrice:** 13100
- **Overall Qual:** 1
- **Gr Liv Area:** 733

##### Entry 3

- **Order:** 727
- **PID:** 902477120
- **SalePrice:** 34900
- **Overall Qual:** 4
- **Gr Liv Area:** 720

##### Entry 4

- **Order:** 2844
- **PID:** 909101330
- **SalePrice:** 35000
- **Overall Qual:** 2
- **Gr Liv Area:** 498

##### Entry 5

- **Order:** 2881
- **PID:** 911175430
- **SalePrice:** 35311
- **Overall Qual:** 2
- **Gr Liv Area:** 480

##### Entry 6

- **Order:** 710
- **PID:** 902205030
- **SalePrice:** 37900
- **Overall Qual:** 3
- **Gr Liv Area:** 968

##### Entry 7

- **Order:** 1902
- **PID:** 534450090
- **SalePrice:** 39300
- **Overall Qual:** 1
- **Gr Liv Area:** 334

##### Entry 8

- **Order:** 1556
- **PID:** 911102170
- **SalePrice:** 40000
- **Overall Qual:** 4
- **Gr Liv Area:** 1317

##### Entry 9

- **Order:** 728
- **PID:** 902477130
- **SalePrice:** 44000
- **Overall Qual:** 3
- **Gr Liv Area:** 797

##### Entry 10

- **Order:** 709
- **PID:** 902205010
- **SalePrice:** 45000
- **Overall Qual:** 2
- **Gr Liv Area:** 612

##### Entry 11

- **Order:** 1768
- **PID:** 528351010
- **SalePrice:** 755000
- **Overall Qual:** 10
- **Gr Liv Area:** 4316

##### Entry 12

- **Order:** 1761
- **PID:** 528320050
- **SalePrice:** 745000
- **Overall Qual:** 10
- **Gr Liv Area:** 4476

##### Entry 13

- **Order:** 2446
- **PID:** 528320060
- **SalePrice:** 625000
- **Overall Qual:** 10
- **Gr Liv Area:** 3627

##### Entry 14

- **Order:** 1064
- **PID:** 528164060
- **SalePrice:** 615000
- **Overall Qual:** 10
- **Gr Liv Area:** 2470

##### Entry 15

- **Order:** 45
- **PID:** 528150070
- **SalePrice:** 611657
- **Overall Qual:** 9
- **Gr Liv Area:** 2364

##### Entry 16

- **Order:** 433
- **PID:** 528110020
- **SalePrice:** 610000
- **Overall Qual:** 10
- **Gr Liv Area:** 2674

##### Entry 17

- **Order:** 1638
- **PID:** 527216080
- **SalePrice:** 591587
- **Overall Qual:** 9
- **Gr Liv Area:** 2338

##### Entry 18

- **Order:** 2451
- **PID:** 528360050
- **SalePrice:** 584500
- **Overall Qual:** 9
- **Gr Liv Area:** 3500

##### Entry 19

- **Order:** 434
- **PID:** 528110090
- **SalePrice:** 582933
- **Overall Qual:** 9
- **Gr Liv Area:** 2822

##### Entry 20

- **Order:** 2333
- **PID:** 527212030
- **SalePrice:** 556581
- **Overall Qual:** 9
- **Gr Liv Area:** 2868

#### interpretation

- SalePrice is complete in the loaded data.
- The target is continuous and is analyzed with regression-oriented statistics rather than class counts.
- 137 observations fall beyond the 1.5-IQR fences; these are review flags, not confirmed errors.

### quality_flags


#### Entry 1

- **name:** Order
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 2

- **name:** PID
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 3

- **name:** MS SubClass
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 208
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 4

- **name:** MS Zoning
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 5

- **name:** Lot Frontage
- **missing_count:** 490
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 187
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 6

- **name:** Lot Area
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 127
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 7

- **name:** Street
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 8

- **name:** Alley
- **missing_count:** 2732
- **high_missingness_flag:** Yes
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 9

- **name:** Lot Shape
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 10

- **name:** Land Contour
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 11

- **name:** Utilities
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 12

- **name:** Lot Config
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 13

- **name:** Land Slope
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 14

- **name:** Neighborhood
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 15

- **name:** Condition 1
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 16

- **name:** Condition 2
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 17

- **name:** Bldg Type
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 18

- **name:** House Style
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 19

- **name:** Overall Qual
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 4
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 20

- **name:** Overall Cond
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 252
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 21

- **name:** Year Built
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** 0
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 9
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 22

- **name:** Year Remod/Add
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** 0
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 23

- **name:** Roof Style
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 24

- **name:** Roof Matl
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 25

- **name:** Exterior 1st
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 26

- **name:** Exterior 2nd
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 27

- **name:** Mas Vnr Type
- **missing_count:** 1775
- **high_missingness_flag:** Yes
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 28

- **name:** Mas Vnr Area
- **missing_count:** 23
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1748
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 200
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 29

- **name:** Exter Qual
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 30

- **name:** Exter Cond
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 31

- **name:** Foundation
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 32

- **name:** Bsmt Qual
- **missing_count:** 80
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 33

- **name:** Bsmt Cond
- **missing_count:** 80
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 34

- **name:** Bsmt Exposure
- **missing_count:** 83
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 35

- **name:** BsmtFin Type 1
- **missing_count:** 80
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 36

- **name:** BsmtFin SF 1
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 930
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 15
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 37

- **name:** BsmtFin Type 2
- **missing_count:** 81
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 38

- **name:** BsmtFin SF 2
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2578
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 351
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 39

- **name:** Bsmt Unf SF
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 244
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 56
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 40

- **name:** Total Bsmt SF
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 79
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 123
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 41

- **name:** Heating
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 42

- **name:** Heating QC
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 43

- **name:** Central Air
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 44

- **name:** Electrical
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 45

- **name:** 1st Flr SF
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 43
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 46

- **name:** 2nd Flr SF
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1678
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 8
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 47

- **name:** Low Qual Fin SF
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2890
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 40
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 48

- **name:** Gr Liv Area
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 75
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 49

- **name:** Bsmt Full Bath
- **missing_count:** 2
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1707
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Yes
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 2
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 50

- **name:** Bsmt Half Bath
- **missing_count:** 2
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2753
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Yes
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 175
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 51

- **name:** Full Bath
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 12
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 4
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 52

- **name:** Half Bath
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1843
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Yes
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 53

- **name:** Bedroom AbvGr
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 8
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 78
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 54

- **name:** Kitchen AbvGr
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 3
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Yes
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 134
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 55

- **name:** Kitchen Qual
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 56

- **name:** TotRms AbvGrd
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 51
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 57

- **name:** Functional
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 58

- **name:** Fireplaces
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1422
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 13
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 59

- **name:** Fireplace Qu
- **missing_count:** 1422
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 60

- **name:** Garage Type
- **missing_count:** 157
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 61

- **name:** Garage Yr Blt
- **missing_count:** 159
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** 1
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 3
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 62

- **name:** Garage Finish
- **missing_count:** 159
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 63

- **name:** Garage Cars
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 157
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 17
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 64

- **name:** Garage Area
- **missing_count:** 1
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 157
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 42
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 65

- **name:** Garage Qual
- **missing_count:** 159
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 66

- **name:** Garage Cond
- **missing_count:** 159
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 67

- **name:** Paved Drive
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 68

- **name:** Wood Deck SF
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1526
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 67
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 69

- **name:** Open Porch SF
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 1300
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 159
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 70

- **name:** Enclosed Porch
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2471
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 459
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 71

- **name:** 3Ssn Porch
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2893
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 37
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 72

- **name:** Screen Porch
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2674
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 256
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 73

- **name:** Pool Area
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2917
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** Yes
- **robust_fence_flag_count:** 13
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 74

- **name:** Pool QC
- **missing_count:** 2917
- **high_missingness_flag:** Yes
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 75

- **name:** Fence
- **missing_count:** 2358
- **high_missingness_flag:** Yes
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 76

- **name:** Misc Feature
- **missing_count:** 2824
- **high_missingness_flag:** Yes
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 77

- **name:** Misc Val
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 2827
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 103
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 78

- **name:** Mo Sold
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** 0
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 79

- **name:** Yr Sold
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** 0
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 80

- **name:** Sale Type
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 81

- **name:** Sale Condition
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** Not recorded
- **zero_count:** Not recorded
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** Not recorded
- **high_cardinality_code_like_flag:** Not recorded
- **zero_heavy_area_flag:** Not recorded
- **robust_fence_flag_count:** Not recorded
- **text_case_or_whitespace_collision_count:** 0
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

#### Entry 82

- **name:** SalePrice
- **missing_count:** 0
- **high_missingness_flag:** No
- **negative_count:** 0
- **zero_count:** 0
- **invalid_month_count:** Not recorded
- **suspicious_year_count_heuristic:** Not recorded
- **few_unique_numeric_flag:** No
- **high_cardinality_code_like_flag:** No
- **zero_heavy_area_flag:** No
- **robust_fence_flag_count:** 137
- **interpretation:** Review indicators only; no automatic correction or removal was performed.

### plot_interpretations


#### numeric


##### Entry 1

- **name:** Lot Frontage

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 2

- **name:** Lot Area

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 3

- **name:** Year Built

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 4

- **name:** Year Remod/Add

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 5

- **name:** Mas Vnr Area

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 6

- **name:** BsmtFin SF 1

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 7

- **name:** BsmtFin SF 2

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 8

- **name:** Bsmt Unf SF

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 9

- **name:** Total Bsmt SF

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 10

- **name:** 1st Flr SF

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 11

- **name:** 2nd Flr SF

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 12

- **name:** Low Qual Fin SF

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 13

- **name:** Gr Liv Area

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 14

- **name:** Bsmt Full Bath

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 15

- **name:** Bsmt Half Bath

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 16

- **name:** Full Bath

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 17

- **name:** Half Bath

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 18

- **name:** Bedroom AbvGr

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 19

- **name:** Kitchen AbvGr

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 20

- **name:** TotRms AbvGrd

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 21

- **name:** Fireplaces

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 22

- **name:** Garage Yr Blt

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 23

- **name:** Garage Cars

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 24

- **name:** Garage Area

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 25

- **name:** Wood Deck SF

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 26

- **name:** Open Porch SF

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 27

- **name:** Enclosed Porch

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 28

- **name:** 3Ssn Porch

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 29

- **name:** Screen Porch

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 30

- **name:** Pool Area

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 31

- **name:** Misc Val

###### plots

- histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 32

- **name:** Mo Sold

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 33

- **name:** Yr Sold

###### plots

- histogram
- box_plot
- **interpretation_source:** Distribution shape is interpreted from the calculated skewness, zero percentage, and IQR review flags; plots do not establish causality or data error.

##### Entry 34

- **name:** SalePrice

###### plots

- raw_histogram
- box_plot
- positive_values_log_x_diagnostic
- **interpretation_source:** Target distribution is interpreted from continuous summary statistics, skewness, and IQR review flags.

#### categorical


##### Entry 1

- **name:** MS SubClass

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 2

- **name:** MS Zoning

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 3

- **name:** Street

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 4

- **name:** Alley

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 5

- **name:** Lot Shape

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 6

- **name:** Land Contour

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 7

- **name:** Utilities

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 8

- **name:** Lot Config

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 9

- **name:** Land Slope

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 10

- **name:** Neighborhood

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 11

- **name:** Condition 1

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 12

- **name:** Condition 2

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 13

- **name:** Bldg Type

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 14

- **name:** House Style

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 15

- **name:** Overall Qual

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 16

- **name:** Overall Cond

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 17

- **name:** Roof Style

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 18

- **name:** Roof Matl

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 19

- **name:** Exterior 1st

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 20

- **name:** Exterior 2nd

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 21

- **name:** Mas Vnr Type

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 22

- **name:** Exter Qual

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 23

- **name:** Exter Cond

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 24

- **name:** Foundation

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 25

- **name:** Bsmt Qual

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 26

- **name:** Bsmt Cond

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 27

- **name:** Bsmt Exposure

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 28

- **name:** BsmtFin Type 1

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 29

- **name:** BsmtFin Type 2

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 30

- **name:** Heating

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 31

- **name:** Heating QC

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 32

- **name:** Central Air

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 33

- **name:** Electrical

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 34

- **name:** Kitchen Qual

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 35

- **name:** Functional

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 36

- **name:** Fireplace Qu

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 37

- **name:** Garage Type

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 38

- **name:** Garage Finish

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 39

- **name:** Garage Qual

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 40

- **name:** Garage Cond

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 41

- **name:** Paved Drive

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 42

- **name:** Pool QC

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 43

- **name:** Fence

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 44

- **name:** Misc Feature

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 45

- **name:** Sale Type

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

##### Entry 46

- **name:** Sale Condition

###### plots

- frequency_bar_chart
- **interpretation_source:** Category plots show observed counts; balance and predictive value are not inferred at the univariate stage.

### interpretation_report


#### Entry 1

- **section:** observation
- **finding:** All 82 variables and 2,930 observations were profiled individually.

#### Entry 2

- **section:** observation
- **finding:** SalePrice is complete and treated as a continuous regression target.

#### Entry 3

- **section:** quality_flag
- **finding:** 5 variables have at least 50% missing values and require domain review.

#### Entry 4

- **section:** quality_flag
- **finding:** 137 SalePrice observations fall beyond the IQR review fences; this is not a confirmed error.

#### Entry 5

- **section:** unresolved_question
- **finding:** Observed values and documented domains have not yet been validated against every allowed range or category constraint.

#### Entry 6

- **section:** unresolved_question
- **finding:** Relationships between predictors and SalePrice are intentionally reserved for bivariate analysis.

### provenance


#### Entry 1

- **source_file:** notebooks/02_Univariate_EDA.ipynb
- **source_type:** executed_analysis_notebook
- **section:** Variable Inventory; Identifier-Like Fields; Numeric Summaries; Categorical Frequencies; Missingness Profile; SalePrice Target Profile; Value and Format Quality Flags; Gap-Completion Checks and Interpretation
- **evidence:** Saved executed outputs and completion checks support the documented univariate results.

#### Entry 2

- **source_file:** Data/AmesHousing.csv
- **source_type:** loaded_dataset
- **section:** All columns
- **evidence:** Actual counts, distributions, frequencies, missingness, and target extremes were calculated from the loaded dataset using the notebook loading method.

#### Entry 3

- **source_file:** https://jse.amstat.org/v19n3/decock/DataDocumentation.txt
- **source_type:** authoritative_external_data_dictionary
- **section:** VARIABLE DESCRIPTIONS
- **evidence:** Supports variable descriptions, roles, measurement classes, and documented ordinal order.

### categorical_integrity_checks


#### Entry 1

- **name:** MS SubClass
- **least_frequent_category:** 150
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 2

- **name:** MS Zoning
- **least_frequent_category:** A (agr)
- **least_frequent_count:** 2
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 3

- **name:** Street
- **least_frequent_category:** Grvl
- **least_frequent_count:** 12
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 4

- **name:** Alley
- **least_frequent_category:** Pave
- **least_frequent_count:** 78
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 5

- **name:** Lot Shape
- **least_frequent_category:** IR3
- **least_frequent_count:** 16
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 6

- **name:** Land Contour
- **least_frequent_category:** Low
- **least_frequent_count:** 60
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 7

- **name:** Utilities
- **least_frequent_category:** NoSeWa
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 8

- **name:** Lot Config
- **least_frequent_category:** FR3
- **least_frequent_count:** 14
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 9

- **name:** Land Slope
- **least_frequent_category:** Sev
- **least_frequent_count:** 16
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 10

- **name:** Neighborhood
- **least_frequent_category:** Landmrk
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 11

- **name:** Condition 1
- **least_frequent_category:** RRNe
- **least_frequent_count:** 6
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 12

- **name:** Condition 2
- **least_frequent_category:** RRAn
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 13

- **name:** Bldg Type
- **least_frequent_category:** 2fmCon
- **least_frequent_count:** 62
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 14

- **name:** House Style
- **least_frequent_category:** 2.5Fin
- **least_frequent_count:** 8
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 15

- **name:** Overall Qual
- **least_frequent_category:** 1
- **least_frequent_count:** 4
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 16

- **name:** Overall Cond
- **least_frequent_category:** 1
- **least_frequent_count:** 7
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 17

- **name:** Roof Style
- **least_frequent_category:** Shed
- **least_frequent_count:** 5
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 18

- **name:** Roof Matl
- **least_frequent_category:** Metal
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 19

- **name:** Exterior 1st
- **least_frequent_category:** ImStucc
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 20

- **name:** Exterior 2nd
- **least_frequent_category:** Other
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 21

- **name:** Mas Vnr Type
- **least_frequent_category:** CBlock
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 22

- **name:** Exter Qual
- **least_frequent_category:** Fa
- **least_frequent_count:** 35
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 23

- **name:** Exter Cond
- **least_frequent_category:** Po
- **least_frequent_count:** 3
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 24

- **name:** Foundation
- **least_frequent_category:** Wood
- **least_frequent_count:** 5
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 25

- **name:** Bsmt Qual
- **least_frequent_category:** Po
- **least_frequent_count:** 2
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 26

- **name:** Bsmt Cond
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 27

- **name:** Bsmt Exposure
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 83
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 28

- **name:** BsmtFin Type 1
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 80
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 29

- **name:** BsmtFin Type 2
- **least_frequent_category:** GLQ
- **least_frequent_count:** 34
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 30

- **name:** Heating
- **least_frequent_category:** Floor
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 31

- **name:** Heating QC
- **least_frequent_category:** Po
- **least_frequent_count:** 3
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 32

- **name:** Central Air
- **least_frequent_category:** N
- **least_frequent_count:** 196
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 33

- **name:** Electrical
- **least_frequent_category:** Mix
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 34

- **name:** Kitchen Qual
- **least_frequent_category:** Po
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 35

- **name:** Functional
- **least_frequent_category:** Sal
- **least_frequent_count:** 2
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 36

- **name:** Fireplace Qu
- **least_frequent_category:** Ex
- **least_frequent_count:** 43
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 37

- **name:** Garage Type
- **least_frequent_category:** CarPort
- **least_frequent_count:** 15
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 38

- **name:** Garage Finish
- **least_frequent_category:** Not recorded
- **least_frequent_count:** 159
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 39

- **name:** Garage Qual
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 40

- **name:** Garage Cond
- **least_frequent_category:** Ex
- **least_frequent_count:** 3
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 41

- **name:** Paved Drive
- **least_frequent_category:** P
- **least_frequent_count:** 62
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 42

- **name:** Pool QC
- **least_frequent_category:** Fa
- **least_frequent_count:** 2
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 43

- **name:** Fence
- **least_frequent_category:** MnWw
- **least_frequent_count:** 12
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 44

- **name:** Misc Feature
- **least_frequent_category:** TenC
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 45

- **name:** Sale Type
- **least_frequent_category:** VWD
- **least_frequent_count:** 1
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

#### Entry 46

- **name:** Sale Condition
- **least_frequent_category:** AdjLand
- **least_frequent_count:** 12
- **blank_or_whitespace_count:** 0
- **case_or_whitespace_collision_count:** 0

##### case_or_whitespace_collisions

- None recorded
- **interpretation:** Category-label formatting was checked; any collision is a review flag, not an automatic correction.

### raw_missing_token_audit


#### Entry 1

- **name:** Order

##### candidate_missing_tokens_found


#### Entry 2

- **name:** PID

##### candidate_missing_tokens_found


#### Entry 3

- **name:** MS SubClass

##### candidate_missing_tokens_found


#### Entry 4

- **name:** MS Zoning

##### candidate_missing_tokens_found


#### Entry 5

- **name:** Lot Frontage

##### candidate_missing_tokens_found

- **:** 490

#### Entry 6

- **name:** Lot Area

##### candidate_missing_tokens_found


#### Entry 7

- **name:** Street

##### candidate_missing_tokens_found


#### Entry 8

- **name:** Alley

##### candidate_missing_tokens_found

- **na:** 2732

#### Entry 9

- **name:** Lot Shape

##### candidate_missing_tokens_found


#### Entry 10

- **name:** Land Contour

##### candidate_missing_tokens_found


#### Entry 11

- **name:** Utilities

##### candidate_missing_tokens_found


#### Entry 12

- **name:** Lot Config

##### candidate_missing_tokens_found


#### Entry 13

- **name:** Land Slope

##### candidate_missing_tokens_found


#### Entry 14

- **name:** Neighborhood

##### candidate_missing_tokens_found


#### Entry 15

- **name:** Condition 1

##### candidate_missing_tokens_found


#### Entry 16

- **name:** Condition 2

##### candidate_missing_tokens_found


#### Entry 17

- **name:** Bldg Type

##### candidate_missing_tokens_found


#### Entry 18

- **name:** House Style

##### candidate_missing_tokens_found


#### Entry 19

- **name:** Overall Qual

##### candidate_missing_tokens_found


#### Entry 20

- **name:** Overall Cond

##### candidate_missing_tokens_found


#### Entry 21

- **name:** Year Built

##### candidate_missing_tokens_found


#### Entry 22

- **name:** Year Remod/Add

##### candidate_missing_tokens_found


#### Entry 23

- **name:** Roof Style

##### candidate_missing_tokens_found


#### Entry 24

- **name:** Roof Matl

##### candidate_missing_tokens_found


#### Entry 25

- **name:** Exterior 1st

##### candidate_missing_tokens_found


#### Entry 26

- **name:** Exterior 2nd

##### candidate_missing_tokens_found


#### Entry 27

- **name:** Mas Vnr Type

##### candidate_missing_tokens_found

- **none:** 1752
- **:** 23

#### Entry 28

- **name:** Mas Vnr Area

##### candidate_missing_tokens_found

- **:** 23

#### Entry 29

- **name:** Exter Qual

##### candidate_missing_tokens_found


#### Entry 30

- **name:** Exter Cond

##### candidate_missing_tokens_found


#### Entry 31

- **name:** Foundation

##### candidate_missing_tokens_found


#### Entry 32

- **name:** Bsmt Qual

##### candidate_missing_tokens_found

- **na:** 79
- **:** 1

#### Entry 33

- **name:** Bsmt Cond

##### candidate_missing_tokens_found

- **na:** 79
- **:** 1

#### Entry 34

- **name:** Bsmt Exposure

##### candidate_missing_tokens_found

- **na:** 79
- **:** 4

#### Entry 35

- **name:** BsmtFin Type 1

##### candidate_missing_tokens_found

- **na:** 79
- **:** 1

#### Entry 36

- **name:** BsmtFin SF 1

##### candidate_missing_tokens_found

- **:** 1

#### Entry 37

- **name:** BsmtFin Type 2

##### candidate_missing_tokens_found

- **na:** 79
- **:** 2

#### Entry 38

- **name:** BsmtFin SF 2

##### candidate_missing_tokens_found

- **:** 1

#### Entry 39

- **name:** Bsmt Unf SF

##### candidate_missing_tokens_found

- **:** 1

#### Entry 40

- **name:** Total Bsmt SF

##### candidate_missing_tokens_found

- **:** 1

#### Entry 41

- **name:** Heating

##### candidate_missing_tokens_found


#### Entry 42

- **name:** Heating QC

##### candidate_missing_tokens_found


#### Entry 43

- **name:** Central Air

##### candidate_missing_tokens_found


#### Entry 44

- **name:** Electrical

##### candidate_missing_tokens_found

- **:** 1

#### Entry 45

- **name:** 1st Flr SF

##### candidate_missing_tokens_found


#### Entry 46

- **name:** 2nd Flr SF

##### candidate_missing_tokens_found


#### Entry 47

- **name:** Low Qual Fin SF

##### candidate_missing_tokens_found


#### Entry 48

- **name:** Gr Liv Area

##### candidate_missing_tokens_found


#### Entry 49

- **name:** Bsmt Full Bath

##### candidate_missing_tokens_found

- **:** 2

#### Entry 50

- **name:** Bsmt Half Bath

##### candidate_missing_tokens_found

- **:** 2

#### Entry 51

- **name:** Full Bath

##### candidate_missing_tokens_found


#### Entry 52

- **name:** Half Bath

##### candidate_missing_tokens_found


#### Entry 53

- **name:** Bedroom AbvGr

##### candidate_missing_tokens_found


#### Entry 54

- **name:** Kitchen AbvGr

##### candidate_missing_tokens_found


#### Entry 55

- **name:** Kitchen Qual

##### candidate_missing_tokens_found


#### Entry 56

- **name:** TotRms AbvGrd

##### candidate_missing_tokens_found


#### Entry 57

- **name:** Functional

##### candidate_missing_tokens_found


#### Entry 58

- **name:** Fireplaces

##### candidate_missing_tokens_found


#### Entry 59

- **name:** Fireplace Qu

##### candidate_missing_tokens_found

- **na:** 1422

#### Entry 60

- **name:** Garage Type

##### candidate_missing_tokens_found

- **na:** 157

#### Entry 61

- **name:** Garage Yr Blt

##### candidate_missing_tokens_found

- **:** 159

#### Entry 62

- **name:** Garage Finish

##### candidate_missing_tokens_found

- **na:** 157
- **:** 2

#### Entry 63

- **name:** Garage Cars

##### candidate_missing_tokens_found

- **:** 1

#### Entry 64

- **name:** Garage Area

##### candidate_missing_tokens_found

- **:** 1

#### Entry 65

- **name:** Garage Qual

##### candidate_missing_tokens_found

- **na:** 158
- **:** 1

#### Entry 66

- **name:** Garage Cond

##### candidate_missing_tokens_found

- **na:** 158
- **:** 1

#### Entry 67

- **name:** Paved Drive

##### candidate_missing_tokens_found


#### Entry 68

- **name:** Wood Deck SF

##### candidate_missing_tokens_found


#### Entry 69

- **name:** Open Porch SF

##### candidate_missing_tokens_found


#### Entry 70

- **name:** Enclosed Porch

##### candidate_missing_tokens_found


#### Entry 71

- **name:** 3Ssn Porch

##### candidate_missing_tokens_found


#### Entry 72

- **name:** Screen Porch

##### candidate_missing_tokens_found


#### Entry 73

- **name:** Pool Area

##### candidate_missing_tokens_found


#### Entry 74

- **name:** Pool QC

##### candidate_missing_tokens_found

- **na:** 2917

#### Entry 75

- **name:** Fence

##### candidate_missing_tokens_found

- **na:** 2358

#### Entry 76

- **name:** Misc Feature

##### candidate_missing_tokens_found

- **na:** 2824

#### Entry 77

- **name:** Misc Val

##### candidate_missing_tokens_found


#### Entry 78

- **name:** Mo Sold

##### candidate_missing_tokens_found


#### Entry 79

- **name:** Yr Sold

##### candidate_missing_tokens_found


#### Entry 80

- **name:** Sale Type

##### candidate_missing_tokens_found


#### Entry 81

- **name:** Sale Condition

##### candidate_missing_tokens_found


#### Entry 82

- **name:** SalePrice

##### candidate_missing_tokens_found

# Phase 1: Bivariate Analysis

- Plan: `plan/01_bivariate.md`
- Notebook: `notebooks/03_Bivariate_EDA.ipynb`
- Execution status: 12 code cells executed with 0 saved errors.
- Output artifacts: 142 files in `outputs/bivariate/`.
- Data treatment: raw values preserved; missingness was reported explicitly; no final feature decisions were made.

## Analysis 1: Setup, Context, and Pair Definitions

### Method
The notebook loaded the documented schema from the analysis context and used documented roles and measurement types to classify predictor candidates. `Order` and `PID` were handled as identifiers rather than ordinary predictors.

### Results
- Dataset shape and schema assertions passed.
- Numeric, categorical, ordinal, predictor-candidate, and identifier groups were established from the documented context.

### Interpretation and Limitations
- These classifications support pairwise profiling only and do not establish final model inclusion.

## Analysis 2: Pair Inventory

### Method
Complete-pair counts and excluded-pair counts were recorded for target, numeric-numeric, categorical-categorical, and missingness relationships.

### Results
- Pair inventory contains 1669 relationship records.
- Multiple-testing summary records {'numeric_predictors_vs_saleprice': '33', 'categorical_predictors_vs_saleprice': '46', 'numeric_predictor_pairs': '528', 'categorical_predictor_pairs': '1035', 'missingness_vs_saleprice': '27'}.

### Interpretation and Limitations
- Pairwise sample counts make missing-value handling visible; they do not imply that missingness is random.

## Analysis 3: Numeric Predictors Versus SalePrice

### Method
Pearson and Spearman associations, bootstrap intervals, complete-pair counts, and automated diagnostic flags were calculated for every documented numeric predictor candidate. Raw-scale scatter plots and supplementary log diagnostics were generated.

### Results
- 33 numeric predictor associations were calculated.
Top 10 records by `spearman`:

- `Gr Liv Area`: `0.7233420361092494`
- `Garage Cars`: `0.7018128798567489`
- `Year Built`: `0.6808223586258558`
- `Garage Area`: `0.6606755562082456`
- `Garage Yr Blt`: `0.6376744009489401`
- `Full Bath`: `0.6341608170156627`
- `Total Bsmt SF`: `0.6061837176162949`
- `Year Remod/Add`: `0.6014539154763043`
- `1st Flr SF`: `0.5815358486332751`
- `Fireplaces`: `0.5261371948356032`
- Automated flags are review flags, not confirmed errors or causal conclusions.

### Interpretation and Limitations
- Stronger bivariate association does not establish causal influence, leakage absence, or final predictive usefulness.
- Pairwise results do not account for confounding, interactions, or multicollinearity.

## Analysis 4: Categorical Predictors Versus SalePrice

### Method
Category counts, proportions, group price summaries, quantiles, Kruskal-Wallis statistics, and epsilon-squared effect sizes were calculated. Missing values were represented as an explicit profiling group.

### Results
- 46 categorical and ordinal predictor comparisons were calculated.
Top 10 records by `epsilon_squared`:

- `Overall Qual`: `0.6606796950834253`
- `Neighborhood`: `0.6105330876244818`
- `Bsmt Qual`: `0.48796187239531563`
- `Exter Qual`: `0.472412746292704`
- `Kitchen Qual`: `0.4468669355812027`
- `Garage Finish`: `0.4038466742815674`
- `Foundation`: `0.36131522640675684`
- `MS SubClass`: `0.36087612778596123`
- `Garage Type`: `0.3593455714534613`
- `Fireplace Qu`: `0.31683859863592617`
- Small categories remain identified in the group-summary artifact rather than being silently grouped.

### Interpretation and Limitations
- Group differences are exploratory associations and may reflect location, property structure, transaction type, or data-collection patterns.
- Ordinal labels were displayed in documented order and were not converted to arbitrary model scores.

## Analysis 5: Numeric Predictor Versus Numeric Predictor

### Method
Pearson and Spearman associations were calculated for all numeric predictor pairs. Physically related pairs received scatter and smooth diagnostic plots.

### Results
- 528 numeric predictor pairs were assessed.
Top 10 records by `spearman`:

- `Year Built`: `0.900386130907564`
- `Garage Cars`: `0.8644248476052407`
- `Total Bsmt SF`: `0.8284767613584287`
- `Gr Liv Area`: `0.8079733572782835`
- `Year Remod/Add`: `0.7422081347144314`
- `Year Built`: `0.7076784201981285`
- `BsmtFin SF 1`: `0.6685118467590719`
- `Bedroom AbvGr`: `0.6663890823227484`
- `Gr Liv Area`: `0.6628303633136938`
- `Lot Frontage`: `0.6594117675703287`
- Pairs marked as redundant are candidates for later multicollinearity review only.

### Interpretation and Limitations
- Redundancy flags do not justify removing variables at this stage.

## Analysis 6: Categorical Predictor Versus Categorical Predictor

### Method
Contingency tables, chi-square statistics, expected-count checks, and Cramer's V were calculated for categorical predictor pairs. Priority pairs received normalized heatmaps.

### Results
- 1035 categorical predictor pairs were assessed.
Top 10 records by `cramers_v`:

- `MS SubClass`: `0.8906225721582276`
- `MS SubClass`: `0.8317344819157839`
- `Exterior 1st`: `0.7425337700888076`
- `Garage Type`: `0.6858115009742715`
- `Garage Qual`: `0.6278094249279914`
- `Overall Qual`: `0.6157316192573645`
- `Garage Finish`: `0.5932948079773895`
- `Garage Finish`: `0.5891240571232396`
- `Exter Qual`: `0.5450782065457036`
- `MS Zoning`: `0.5438810167596885`
- Expected-count warnings are retained because tiny combinations can make chi-square approximations unstable.

### Interpretation and Limitations
- Categorical association strength does not establish causation or determine final encoding or feature selection.

## Analysis 7: Missingness Versus SalePrice

### Method
Observed-versus-missing price summaries, Mann-Whitney tests, rank-biserial effects, and two-group plots were produced for every variable with missing values.

### Results
- 27 missingness relationships were assessed.
Top 10 records by `rank_biserial_effect`:

- `BsmtFin SF 2`: `0.9491293956981905`
- `BsmtFin SF 1`: `0.9491293956981905`
- `Total Bsmt SF`: `0.9491293956981905`
- `Bsmt Unf SF`: `0.9491293956981905`
- `Garage Type`: `0.7326448625393638`
- `Garage Finish`: `0.7248592225407353`
- `Garage Yr Blt`: `0.7248592225407353`
- `Garage Qual`: `0.7248592225407353`
- `Garage Cond`: `0.7248592225407353`
- `BsmtFin Type 1`: `0.6987631578947369`

### Interpretation and Limitations
- Missingness associations may reflect structural absence, collection practice, or selection effects. Missing values were not interpreted as absence automatically.

## Analysis 8: Target and Data-Quality Relationships

### Method
`Gr Liv Area`, transaction condition, transaction type, sale year, identifiers, and target relationships were audited with plots and summaries.

### Results
- 6 target-quality pair records were produced.
- Identifier relationships were retained as audits and excluded from predictor conclusions.
- Unusual observations remain review flags rather than confirmed data errors.

### Interpretation and Limitations
- No observations were deleted or corrected based on bivariate review.

## Analysis 9: Multiple-Testing and Interpretation Controls

### Method
Benjamini-Hochberg exploratory adjustments were added to target-association p-value tables. Effect sizes, confidence intervals, sample sizes, and plots remain primary evidence.

### Results
- Test counts were recorded in `outputs/bivariate/multiple_testing_summary.csv`: {'numeric_predictors_vs_saleprice': '33', 'categorical_predictors_vs_saleprice': '46', 'numeric_predictor_pairs': '528', 'categorical_predictor_pairs': '1035', 'missingness_vs_saleprice': '27'}.

### Interpretation and Limitations
- Adjusted p-values are exploratory controls and do not convert this observational analysis into confirmatory causal evidence.

## Analysis 10: Completion Checks and Interpretation Boundary

### Method
The notebook asserted coverage of every documented numeric and categorical predictor candidate, identifier exclusion from ordinary predictor conclusions, and creation of required output tables.

### Results
- Bivariate completion checks passed.
- The notebook completed with 12 executed code cells and 0 errors.
- No causal claims, final feature decisions, transformations, or modeling conclusions were made.

### Interpretation and Limitations
- Findings are exploratory pairwise evidence for later inference, representation, diagnostics, and model-development decisions.

## Complete Artifact Register

Every generated table and plot is listed below. The artifacts preserve the complete detailed results beyond the narrative summaries above.

#### Plot: `categorical_pair_Bldg Type_House Style.png`

- Artifact: `outputs/bivariate/categorical_pair_Bldg Type_House Style.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_Bsmt Qual_Bsmt Cond.png`

- Artifact: `outputs/bivariate/categorical_pair_Bsmt Qual_Bsmt Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_Exter Qual_Exter Cond.png`

- Artifact: `outputs/bivariate/categorical_pair_Exter Qual_Exter Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_Garage Qual_Garage Cond.png`

- Artifact: `outputs/bivariate/categorical_pair_Garage Qual_Garage Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_Garage Type_Garage Finish.png`

- Artifact: `outputs/bivariate/categorical_pair_Garage Type_Garage Finish.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_MS Zoning_Neighborhood.png`

- Artifact: `outputs/bivariate/categorical_pair_MS Zoning_Neighborhood.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_pair_Sale Type_Sale Condition.png`

- Artifact: `outputs/bivariate/categorical_pair_Sale Type_Sale Condition.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `categorical_predictor_pairs.csv`

- Artifact: `outputs/bivariate/categorical_predictor_pairs.csv`
- Rows: 1035
- Columns: variable_a, variable_b, complete_profile_rows, chi2, p_value, degrees_of_freedom, cramers_v, minimum_expected_count, small_expected_count_flag
- Result record: The complete table is preserved as the source artifact.

#### Table: `categorical_predictors_vs_saleprice.csv`

- Artifact: `outputs/bivariate/categorical_predictors_vs_saleprice.csv`
- Rows: 46
- Columns: predictor, complete_pairs, missing_pairs, category_count_including_missing, kruskal_wallis_h, kruskal_wallis_p, epsilon_squared, kruskal_p_bh
- Result record: The complete table is preserved as the source artifact.

#### Table: `categorical_saleprice_group_summaries.csv`

- Artifact: `outputs/bivariate/categorical_saleprice_group_summaries.csv`
- Rows: 318
- Columns: predictor, category, count, proportion, saleprice_mean, saleprice_median, saleprice_std, saleprice_iqr, saleprice_min, saleprice_max, saleprice_q25, saleprice_q75, small_category_flag
- Result record: The complete table is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Alley.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Alley.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Bldg Type.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Bldg Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Bsmt Cond.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Bsmt Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Bsmt Exposure.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Bsmt Exposure.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Bsmt Qual.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Bsmt Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_BsmtFin Type 1.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_BsmtFin Type 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_BsmtFin Type 2.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_BsmtFin Type 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Central Air.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Central Air.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Condition 1.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Condition 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Condition 2.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Condition 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Electrical.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Electrical.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Exter Cond.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Exter Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Exter Qual.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Exter Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Exterior 1st.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Exterior 1st.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Exterior 2nd.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Exterior 2nd.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Fence.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Fence.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Fireplace Qu.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Fireplace Qu.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Foundation.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Foundation.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Functional.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Functional.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Garage Cond.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Garage Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Garage Finish.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Garage Finish.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Garage Qual.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Garage Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Garage Type.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Garage Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Heating QC.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Heating QC.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Heating.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Heating.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_House Style.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_House Style.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Kitchen Qual.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Kitchen Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Land Contour.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Land Contour.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Land Slope.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Land Slope.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Lot Config.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Lot Config.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Lot Shape.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Lot Shape.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Mas Vnr Type.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Mas Vnr Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Misc Feature.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Misc Feature.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_MS SubClass.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_MS SubClass.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_MS Zoning.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_MS Zoning.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Neighborhood.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Neighborhood.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Overall Cond.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Overall Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Overall Qual.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Overall Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Paved Drive.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Paved Drive.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Pool QC.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Pool QC.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Roof Matl.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Roof Matl.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Roof Style.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Roof Style.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Sale Condition.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Sale Condition.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Sale Type.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Sale Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Street.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Street.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `categorical_vs_saleprice_Utilities.png`

- Artifact: `outputs/bivariate/categorical_vs_saleprice_Utilities.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_1st Flr SF.png`

- Artifact: `outputs/bivariate/log_diagnostic_1st Flr SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Bsmt Half Bath.png`

- Artifact: `outputs/bivariate/log_diagnostic_Bsmt Half Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_BsmtFin SF 1.png`

- Artifact: `outputs/bivariate/log_diagnostic_BsmtFin SF 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_BsmtFin SF 2.png`

- Artifact: `outputs/bivariate/log_diagnostic_BsmtFin SF 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Gr Liv Area.png`

- Artifact: `outputs/bivariate/log_diagnostic_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Lot Area.png`

- Artifact: `outputs/bivariate/log_diagnostic_Lot Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Lot Frontage.png`

- Artifact: `outputs/bivariate/log_diagnostic_Lot Frontage.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Low Qual Fin SF.png`

- Artifact: `outputs/bivariate/log_diagnostic_Low Qual Fin SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Mas Vnr Area.png`

- Artifact: `outputs/bivariate/log_diagnostic_Mas Vnr Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `log_diagnostic_Total Bsmt SF.png`

- Artifact: `outputs/bivariate/log_diagnostic_Total Bsmt SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `missingness_vs_saleprice.csv`

- Artifact: `outputs/bivariate/missingness_vs_saleprice.csv`
- Rows: 27
- Columns: variable, observed_count, missing_count, observed_median, missing_median, observed_iqr, missing_iqr, mann_whitney_p, rank_biserial_effect
- Result record: The complete table is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Alley.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Alley.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Cond.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Exposure.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Exposure.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Full Bath.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Full Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Half Bath.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Half Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Qual.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Bsmt Unf SF.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Bsmt Unf SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_BsmtFin SF 1.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_BsmtFin SF 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_BsmtFin SF 2.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_BsmtFin SF 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_BsmtFin Type 1.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_BsmtFin Type 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_BsmtFin Type 2.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_BsmtFin Type 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Electrical.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Electrical.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Fence.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Fence.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Fireplace Qu.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Fireplace Qu.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Area.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Cars.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Cars.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Cond.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Cond.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Finish.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Finish.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Qual.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Type.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Garage Yr Blt.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Garage Yr Blt.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Lot Frontage.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Lot Frontage.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Mas Vnr Area.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Mas Vnr Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Mas Vnr Type.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Mas Vnr Type.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Misc Feature.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Misc Feature.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Pool QC.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Pool QC.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `missingness_vs_saleprice_Total Bsmt SF.png`

- Artifact: `outputs/bivariate/missingness_vs_saleprice_Total Bsmt SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `multiple_testing_summary.csv`

- Artifact: `outputs/bivariate/multiple_testing_summary.csv`
- Rows: 1
- Columns: numeric_predictors_vs_saleprice, categorical_predictors_vs_saleprice, numeric_predictor_pairs, categorical_predictor_pairs, missingness_vs_saleprice
- Result record: The complete table is preserved as the source artifact.

#### Plot: `numeric_pair_1st Flr SF_Gr Liv Area.png`

- Artifact: `outputs/bivariate/numeric_pair_1st Flr SF_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_pair_Garage Cars_Garage Area.png`

- Artifact: `outputs/bivariate/numeric_pair_Garage Cars_Garage Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_pair_Total Bsmt SF_BsmtFin SF 1.png`

- Artifact: `outputs/bivariate/numeric_pair_Total Bsmt SF_BsmtFin SF 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_pair_Year Built_Year Remod_Add.png`

- Artifact: `outputs/bivariate/numeric_pair_Year Built_Year Remod_Add.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `numeric_predictor_pairs.csv`

- Artifact: `outputs/bivariate/numeric_predictor_pairs.csv`
- Rows: 528
- Columns: variable_a, variable_b, complete_pairs, excluded_pairs, pearson, pearson_p, spearman, spearman_p, redundancy_flag
- Result record: The complete table is preserved as the source artifact.

#### Table: `numeric_predictors_vs_saleprice.csv`

- Artifact: `outputs/bivariate/numeric_predictors_vs_saleprice.csv`
- Rows: 33
- Columns: predictor, complete_pairs, excluded_pairs, pearson, pearson_p, pearson_ci_low, pearson_ci_high, spearman, spearman_p, spearman_ci_low, spearman_ci_high, diagnostic_flags, spearman_p_bh
- Result record: The complete table is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_1st Flr SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_1st Flr SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_2nd Flr SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_2nd Flr SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_3Ssn Porch.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_3Ssn Porch.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Bedroom AbvGr.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Bedroom AbvGr.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Bsmt Full Bath.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Bsmt Full Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Bsmt Half Bath.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Bsmt Half Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Bsmt Unf SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Bsmt Unf SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_BsmtFin SF 1.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_BsmtFin SF 1.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_BsmtFin SF 2.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_BsmtFin SF 2.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Enclosed Porch.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Enclosed Porch.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Fireplaces.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Fireplaces.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Full Bath.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Full Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Garage Area.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Garage Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Garage Cars.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Garage Cars.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Garage Yr Blt.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Garage Yr Blt.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Gr Liv Area.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Half Bath.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Half Bath.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Kitchen AbvGr.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Kitchen AbvGr.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Lot Area.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Lot Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Lot Frontage.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Lot Frontage.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Low Qual Fin SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Low Qual Fin SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Mas Vnr Area.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Mas Vnr Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Misc Val.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Misc Val.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Mo Sold.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Mo Sold.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Open Porch SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Open Porch SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Pool Area.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Pool Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Screen Porch.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Screen Porch.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Total Bsmt SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Total Bsmt SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_TotRms AbvGrd.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_TotRms AbvGrd.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Wood Deck SF.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Wood Deck SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Year Built.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Year Built.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Year Remod_Add.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Year Remod_Add.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `numeric_vs_saleprice_Yr Sold.png`

- Artifact: `outputs/bivariate/numeric_vs_saleprice_Yr Sold.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `pair_inventory.csv`

- Artifact: `outputs/bivariate/pair_inventory.csv`
- Rows: 1669
- Columns: variable_a, variable_b, role_a, role_b, measurement_type_a, measurement_type_b, pair_type, complete_pairs, excluded_pairs_due_to_missingness, planned_statistic, planned_visualization
- Result record: The complete table is preserved as the source artifact.

#### Plot: `quality_Gr Liv Area.png`

- Artifact: `outputs/bivariate/quality_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `quality_Order.png`

- Artifact: `outputs/bivariate/quality_Order.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `quality_PID.png`

- Artifact: `outputs/bivariate/quality_PID.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `quality_Sale Condition_summary.csv`

- Artifact: `outputs/bivariate/quality_Sale Condition_summary.csv`
- Rows: 6
- Columns: Sale Condition, count, median, mean
- Result record: The complete table is preserved as the source artifact.

#### Table: `quality_Sale Type_summary.csv`

- Artifact: `outputs/bivariate/quality_Sale Type_summary.csv`
- Rows: 10
- Columns: Sale Type, count, median, mean
- Result record: The complete table is preserved as the source artifact.

#### Plot: `quality_Yr Sold.png`

- Artifact: `outputs/bivariate/quality_Yr Sold.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `target_quality_pair_inventory.csv`

- Artifact: `outputs/bivariate/target_quality_pair_inventory.csv`
- Rows: 6
- Columns: variable, target, complete_pairs, excluded_pairs
- Result record: The complete table is preserved as the source artifact.

# Phase 2: Statistical Inference

- Plan: `plan/02_statistical_inference.md`
- Notebook: `notebooks/04_Statistical_Inference.ipynb`
- Execution status: 8 code cells executed with 0 saved errors.
- Output artifacts: 9 files in `outputs/statistical_inference/`.
- Data treatment: raw values preserved; missingness and observational limitations were reported explicitly.

## Analysis 1: Observational Design and Hypothesis Register

### Method
The observational unit, target scope, independence assumptions, and comparison questions were recorded before inferential tests.

### Results
- The hypothesis register contains 4 pre-specified questions.
- The target population and limits on generalization were stated.

### Interpretation and Limitations
- The data are observational and the analysis does not establish causal effects.

## Analysis 2: Bootstrap Confidence Intervals and Effect Sizes

### Method
Bootstrap confidence intervals were calculated for SalePrice summaries using a fixed random seed. Estimates and intervals are sampling-uncertainty summaries under the resampling assumptions.

### Results
- The confidence-interval table contains 3 estimands.
- Mean, median, and standard-deviation bootstrap summaries were produced.

### Interpretation and Limitations
- Confidence intervals do not establish causation or guarantee population representativeness beyond the documented Ames context.

## Analysis 3: Two-Group Comparisons

### Method
Welch t-tests and Mann-Whitney tests were combined with bootstrap mean contrasts, Cohen's d, and rank-biserial effect sizes for selected binary variables.

### Results
- The two-group comparison table contains 1 comparisons.
- Sample sizes, mean contrasts, confidence intervals, p-values, and effect sizes are preserved in the source table.

### Interpretation and Limitations
- Statistical significance and practical magnitude must be considered separately.

## Analysis 4: One-Way ANOVA, Kruskal-Wallis, and Post-Hoc Comparisons

### Method
One-way ANOVA and Kruskal-Wallis omnibus tests were calculated for selected multi-level factors. Post-hoc Mann-Whitney comparisons were performed after omnibus comparisons and adjusted within factor families.

### Results
- Omnibus table rows: 2; post-hoc comparison rows: 361.
- Eta-squared and epsilon-squared effect sizes are preserved.

### Interpretation and Limitations
- Small groups and non-normal target behavior limit simple parametric interpretations.

## Analysis 5: ANOVA as a Regression Representation

### Method
Categorical indicators were represented in additive and interaction least-squares design matrices. Residual sums of squares and an extra-term F comparison connect ANOVA to the linear-model family.

### Results
- The additive-versus-interaction comparison contains 2 model rows.
- Reference categories and indicator construction were retained in the notebook design-matrix output.

### Interpretation and Limitations
- The regression representation describes conditional group associations and does not establish causal effects.

## Analysis 6: Multiple-Testing, Error Types, Power, and Practical Significance

### Method
Test families and exploratory multiple-testing controls were recorded. Type I error, Type II error, power, null and alternative hypotheses, and practical significance were documented as interpretation concepts.

### Results
- Multiple-testing summary rows: 3.
- No post-hoc practical effect threshold was invented after inspecting results.

### Interpretation and Limitations
- P-values are supporting evidence rather than standalone evidence of importance.

## Analysis 7: Assumption Checks and Sensitivity

### Method
Independence, normality, variance, expected-count, missingness, and small-group considerations were recorded with sensitivity implications.

### Results
- Assumption and sensitivity table rows: 4.
- Welch and non-parametric comparisons were retained where equal-variance or normality assumptions were not established.

### Interpretation and Limitations
- No observations were removed because of an assumption flag.

## Analysis 8: Completion Checks and Interpretation Boundary

### Method
The notebook asserted creation of the required inferential outputs and stated the boundary between statistical association and predictive modeling.

### Results
- Statistical inference completion checks passed.
- No causal or final predictive conclusions were made.

### Interpretation and Limitations
- These results inform later regression and modeling stages but do not select final predictors by themselves.

## Complete Artifact Register

Every generated inference table and plot is listed below.

#### Table: `assumption_checks_and_sensitivity.csv`

- Artifact: `outputs/statistical_inference/assumption_checks_and_sensitivity.csv`
- Rows: 4
- Columns: assumption, status, evidence
- Result record: The complete table is preserved as the source artifact.

#### Table: `bootstrap_confidence_intervals.csv`

- Artifact: `outputs/statistical_inference/bootstrap_confidence_intervals.csv`
- Rows: 3
- Columns: estimand, sample_size, estimate, ci_low, ci_high
- Result record: The complete table is preserved as the source artifact.

#### Table: `hypothesis_register.csv`

- Artifact: `outputs/statistical_inference/hypothesis_register.csv`
- Rows: 4
- Columns: question, null, alternative, method, practical_effect
- Result record: The complete table is preserved as the source artifact.

#### Table: `inference_multiple_testing_summary.csv`

- Artifact: `outputs/statistical_inference/inference_multiple_testing_summary.csv`
- Rows: 3
- Columns: family, tests, control
- Result record: The complete table is preserved as the source artifact.

#### Table: `one_way_omnibus_tests.csv`

- Artifact: `outputs/statistical_inference/one_way_omnibus_tests.csv`
- Rows: 2
- Columns: variable, groups_tested, sample_size, anova_f, anova_p, kruskal_h, kruskal_p, eta_squared, epsilon_squared
- Result record: The complete table is preserved as the source artifact.

#### Table: `one_way_posthoc_tests.csv`

- Artifact: `outputs/statistical_inference/one_way_posthoc_tests.csv`
- Rows: 361
- Columns: variable, group_a, group_b, n_a, n_b, p_value, median_difference, p_value_bh
- Result record: The complete table is preserved as the source artifact.

#### Plot: `saleprice_inference_distribution.png`

- Artifact: `outputs/statistical_inference/saleprice_inference_distribution.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `two_group_comparisons.csv`

- Artifact: `outputs/statistical_inference/two_group_comparisons.csv`
- Rows: 1
- Columns: variable, group_a, group_b, n_a, n_b, mean_a, mean_b, mean_difference_a_minus_b, difference_ci_low, difference_ci_high, welch_t, welch_p, mann_whitney_u, mann_whitney_p, cohens_d, rank_biserial_effect
- Result record: The complete table is preserved as the source artifact.

#### Table: `two_way_anova_regression_comparison.csv`

- Artifact: `outputs/statistical_inference/two_way_anova_regression_comparison.csv`
- Rows: 2
- Columns: model, sample_size, rank, rss, extra_terms, f_statistic, p_value
- Result record: The complete table is preserved as the source artifact.

# Phase 3: Simple Linear Regression

- Plan: `plan/03_simple_linear_regression.md`
- Notebook: `notebooks/05_Simple_Linear_Regression.ipynb`
- Execution status: 7 code cells executed with 0 saved errors.
- Output artifacts: 15 files in `outputs/simple_regression/`.
- Data treatment: each predictor was fitted separately on complete pairs; no model was declared final.

## Analysis 1: Setup and Model Definitions

### Method
Selected predictors were modeled one at a time against `SalePrice`. `Overall Qual` was treated as an ordinal score for educational demonstration only.

### Results
- The dataset and selected predictor assertions passed.
- The conditional mean interpretation and linear error representation were established.

### Interpretation and Limitations
- Single-predictor relationships do not account for confounding or shared information among property attributes.

## Analysis 2: OLS Estimates, Inference, and Metrics

### Method
For each selected predictor, the notebook explicitly formed the intercept-and-slope design matrix and calculated least-squares coefficients, residuals, RSS, TSS, explained variation, degrees of freedom, standard errors, t-statistics, F-statistics, confidence intervals, RMSE, MAE, `R^2`, and adjusted `R^2`.

### Results
- The coefficient and inference table contains 5 predictor models.
- Complete-pair counts and excluded missing observations are preserved in the table.

### Interpretation and Limitations
- Coefficients describe fitted associations under the simple linear model; they are not causal effects.

## Analysis 3: Fitted Values, Residuals, and Intervals

### Method
The notebook calculated confidence intervals for the conditional mean and wider prediction intervals for individual observations, then saved fitted-versus-observed and residual-versus-fitted plots.

### Results
- The interval table contains 500 grid rows.
- Residual examples were saved for each selected predictor.

### Interpretation and Limitations
- Confidence intervals and prediction intervals answer different questions and must not be conflated.

## Analysis 4: Scikit-Learn Pipeline Verification

### Method
Each single-predictor model was fitted through the reusable scikit-learn pipeline, with preprocessing and estimator kept together.

### Results
- Pipeline verification contains 5 models.
- Manual OLS fitted values and pipeline predictions were checked for numerical agreement.

### Interpretation and Limitations
- Pipeline verification confirms implementation consistency; it does not constitute out-of-sample validation.

## Analysis 5: Matrix and Geometric OLS Demonstration

### Method
The projection matrix was used to reproduce fitted values and check residual orthogonality to the design-matrix columns.

### Results
- Matrix geometry checks contain 4 reported quantities.

### Interpretation and Limitations
- The geometric demonstration explains OLS computation; it does not establish model adequacy.

## Analysis 6: Log-Target Diagnostic and Prediction Versus Inference

### Method
Log-scale target relationships were inspected as diagnostics without replacing the stored target. The notebook explicitly separated coefficient uncertainty, mean-response intervals, individual prediction intervals, and future generalization.

### Results
- Log-target diagnostic rows: 5.
- Bias and variance were introduced conceptually for later validation work.

### Interpretation and Limitations
- Training fit is not evidence of out-of-sample performance; later phases must use validation and cross-validation.

## Analysis 7: Completion Checks and Interpretation Boundary

### Method
The notebook asserted required artifact creation, predictor coverage, and pipeline agreement.

### Results
- Simple linear regression completion checks passed.
- No model was declared final.

### Interpretation and Limitations
- Results are educational simple-regression evidence and do not determine final features, transformations, or models.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `fitted_and_prediction_intervals.csv`

- Artifact: `outputs/simple_regression/fitted_and_prediction_intervals.csv`
- Rows: 500
- Columns: predictor, x, fitted_mean, mean_ci_low, mean_ci_high, prediction_low, prediction_high
- Result record: The complete table is preserved as the source artifact.

#### Plot: `fitted_intervals_residuals_Garage Area.png`

- Artifact: `outputs/simple_regression/fitted_intervals_residuals_Garage Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `fitted_intervals_residuals_Gr Liv Area.png`

- Artifact: `outputs/simple_regression/fitted_intervals_residuals_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `fitted_intervals_residuals_Overall Qual.png`

- Artifact: `outputs/simple_regression/fitted_intervals_residuals_Overall Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `fitted_intervals_residuals_Total Bsmt SF.png`

- Artifact: `outputs/simple_regression/fitted_intervals_residuals_Total Bsmt SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `fitted_intervals_residuals_Year Built.png`

- Artifact: `outputs/simple_regression/fitted_intervals_residuals_Year Built.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `log_target_diagnostics.csv`

- Artifact: `outputs/simple_regression/log_target_diagnostics.csv`
- Rows: 5
- Columns: predictor, positive_pairs, log_pearson, p_value
- Result record: The complete table is preserved as the source artifact.

#### Table: `ols_matrix_geometry_check.csv`

- Artifact: `outputs/simple_regression/ols_matrix_geometry_check.csv`
- Rows: 4
- Columns: quantity, value
- Result record: The complete table is preserved as the source artifact.

#### Table: `pipeline_verification.csv`

- Artifact: `outputs/simple_regression/pipeline_verification.csv`
- Rows: 5
- Columns: predictor, manual_pipeline_max_absolute_difference, pipeline_rmse
- Result record: The complete table is preserved as the source artifact.

#### Table: `residual_examples_Garage Area.csv`

- Artifact: `outputs/simple_regression/residual_examples_Garage Area.csv`
- Rows: 10
- Columns: x, y, fitted, residual
- Result record: The complete table is preserved as the source artifact.

#### Table: `residual_examples_Gr Liv Area.csv`

- Artifact: `outputs/simple_regression/residual_examples_Gr Liv Area.csv`
- Rows: 10
- Columns: x, y, fitted, residual
- Result record: The complete table is preserved as the source artifact.

#### Table: `residual_examples_Overall Qual.csv`

- Artifact: `outputs/simple_regression/residual_examples_Overall Qual.csv`
- Rows: 10
- Columns: x, y, fitted, residual
- Result record: The complete table is preserved as the source artifact.

#### Table: `residual_examples_Total Bsmt SF.csv`

- Artifact: `outputs/simple_regression/residual_examples_Total Bsmt SF.csv`
- Rows: 10
- Columns: x, y, fitted, residual
- Result record: The complete table is preserved as the source artifact.

#### Table: `residual_examples_Year Built.csv`

- Artifact: `outputs/simple_regression/residual_examples_Year Built.csv`
- Rows: 10
- Columns: x, y, fitted, residual
- Result record: The complete table is preserved as the source artifact.

#### Table: `simple_regression_inference_metrics.csv`

- Artifact: `outputs/simple_regression/simple_regression_inference_metrics.csv`
- Rows: 5
- Columns: predictor, n, missing_excluded, intercept, slope, intercept_se, slope_se, slope_t, slope_p, slope_ci_low, slope_ci_high, f_statistic, f_p_value, residual_df, rss, tss, explained_variation, r2, adjusted_r2, rmse, mae
- Result record: The complete table is preserved as the source artifact.

# Phase 4: Multiple Regression and ANOVA

- Plan: `plan/04_multiple_regression_anova.md`
- Notebook: `notebooks/06_Multiple_Regression_ANOVA.ipynb`
- Execution status: 6 code cells executed with 0 saved errors.
- Output artifacts: 10 files in `outputs/multiple_regression_anova/`.
- Data treatment: preprocessing remained inside the scikit-learn pipeline; identifiers were excluded from the model specification.

## Analysis 1: Modeling Specification and Design Matrix

### Method
A small mixed-type predictor set was specified with numeric fields, categorical fields, reference-category encoding, pipeline imputation, and explicit identifier exclusion.

### Results
- Variable specification rows: 11.
- The design excluded `Order` and `PID` from ordinary predictors.

### Interpretation and Limitations
- The specification is a documented baseline, not a final feature-selection decision.

## Analysis 2: Additive Multiple Regression Pipeline

### Method
A scikit-learn pipeline combined imputation, categorical encoding, and linear regression. Training and validation performance were compared without a final test set.

### Results
- Training and validation metric rows: 2.
- Validation prediction and observed-value artifacts were generated.

### Interpretation and Limitations
- Development performance is not final generalization evidence.

## Analysis 3: Explicit Additive OLS and Partial Effects

### Method
A complete-case indicator design matrix was used to calculate conditional coefficients, standard errors, t-statistics, p-values, and confidence intervals.

### Results
- Coefficient rows: 66; design-matrix columns: 66.
- Coefficients are interpreted as associations holding the other included variables constant.

### Interpretation and Limitations
- Conditional coefficients can differ from marginal relationships because predictors share information; this is not evidence of causation.

## Analysis 4: Marginal Versus Partial Associations

### Method
Selected marginal Pearson associations were compared with coefficients from the additive model.

### Results
- Marginal-versus-partial comparison rows: 4.

### Interpretation and Limitations
- Marginal and partial quantities answer different questions and should not be treated as interchangeable.

## Analysis 5: One-Way ANOVA as Regression

### Method
The `Overall Qual` group comparison was calculated through an omnibus test and an indicator-based regression representation.

### Results
- ANOVA-regression equivalence rows: 1.
- Group comparisons and dummy-variable regression were treated as related linear-model formulations.

### Interpretation and Limitations
- Group differences are conditional associations in this observational dataset.

## Analysis 6: Two-Way ANOVA and Interaction

### Method
A quality-by-neighborhood interaction was compared with an additive model using residual sums of squares, an extra-term F comparison, and conditional group summaries.

### Results
- Interaction report rows: 1; conditional summary rows: 22.
- Conditional interaction plot was generated.

### Interpretation and Limitations
- Interaction evidence identifies a representation question for later modeling; it does not establish a causal interaction.

## Analysis 7: Completion Checks and Interpretation Boundary

### Method
The notebook asserted required artifact creation and identifier exclusion.

### Results
- Multiple regression and ANOVA completion checks passed.
- No causal or final-model conclusion was made.

### Interpretation and Limitations
- Results inform diagnostics, transformations, interactions, and model assessment in later phases.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `design_matrix_columns.csv`

- Artifact: `outputs/multiple_regression_anova/design_matrix_columns.csv`
- Rows: 66
- Columns: design_matrix_column
- Result record: The complete table is preserved as the source artifact.

#### Table: `marginal_vs_partial_effects.csv`

- Artifact: `outputs/multiple_regression_anova/marginal_vs_partial_effects.csv`
- Rows: 4
- Columns: variable, marginal_pearson, partial_coefficient, partial_p_value
- Result record: The complete table is preserved as the source artifact.

#### Table: `modeling_variable_specification.csv`

- Artifact: `outputs/multiple_regression_anova/modeling_variable_specification.csv`
- Rows: 11
- Columns: variable, representation, missing_handling
- Result record: The complete table is preserved as the source artifact.

#### Table: `multiple_regression_coefficients.csv`

- Artifact: `outputs/multiple_regression_anova/multiple_regression_coefficients.csv`
- Rows: 66
- Columns: term, coefficient, standard_error, t_statistic, p_value, ci_low, ci_high
- Result record: The complete table is preserved as the source artifact.

#### Table: `multiple_regression_train_validation_metrics.csv`

- Artifact: `outputs/multiple_regression_anova/multiple_regression_train_validation_metrics.csv`
- Rows: 2
- Columns: split, rmse, mae, r2
- Result record: The complete table is preserved as the source artifact.

#### Plot: `multiple_regression_validation_predictions.png`

- Artifact: `outputs/multiple_regression_anova/multiple_regression_validation_predictions.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `one_way_anova_regression_equivalence.csv`

- Artifact: `outputs/multiple_regression_anova/one_way_anova_regression_equivalence.csv`
- Rows: 1
- Columns: factor, groups, sample_size, anova_f, anova_p, eta_squared, regression_rank, regression_rss
- Result record: The complete table is preserved as the source artifact.

#### Table: `quality_neighborhood_conditional_summaries.csv`

- Artifact: `outputs/multiple_regression_anova/quality_neighborhood_conditional_summaries.csv`
- Rows: 22
- Columns: quality_group, Neighborhood, count, mean, median
- Result record: The complete table is preserved as the source artifact.

#### Table: `quality_neighborhood_interaction.csv`

- Artifact: `outputs/multiple_regression_anova/quality_neighborhood_interaction.csv`
- Rows: 1
- Columns: sample_size, neighborhood_levels, additive_rss, interaction_rss, additive_rank, interaction_rank, extra_terms, f_statistic, p_value
- Result record: The complete table is preserved as the source artifact.

#### Plot: `quality_neighborhood_interaction.png`

- Artifact: `outputs/multiple_regression_anova/quality_neighborhood_interaction.png`
- Result record: The generated plot is preserved as the source artifact.

# Phase 5: Regression Diagnostics

- Plan: `plan/05_regression_diagnostics.md`
- Notebook: `notebooks/07_Regression_Diagnostics.ipynb`
- Execution status: 5 code cells executed with 0 saved errors.
- Output artifacts: 11 files in `outputs/regression_diagnostics/`.
- Data treatment: diagnostics used development data; flagged observations were retained and only excluded in a labeled sensitivity comparison.

## Analysis 1: Development Model and Assumptions

### Method
A selected expanded OLS design was fitted on development data only. Linearity, independence, constant variance, residual normality, leverage, and influence were treated as assumptions to examine.

### Results
- The standardized residual and influence table contains 2342 development observations.
- Response-outlier, high-leverage, and influence flags were calculated jointly rather than used as automatic deletion rules.

### Interpretation and Limitations
- Independence remains a substantive assumption requiring domain and resampling review.

## Analysis 2: Residual and Assumption Diagnostics

### Method
Residual-versus-fitted, scale-location, Q-Q, leverage, Cook's distance, and influence views were produced. Normality and variance checks were reported with sample-size and inferential limitations.

### Results
- Formal diagnostic-check rows: 3.
- A complete multi-panel diagnostic plot set was generated.

### Interpretation and Limitations
- Residual normality is primarily relevant to classical inference and is not a blanket requirement for useful prediction.
- Formal tests are interpreted with plots and effect magnitude rather than p-values alone.

## Analysis 3: Predictor-Specific and Unusual-Observation Review

### Method
Residuals were plotted against selected predictors, including `Gr Liv Area`, and unusual observations were ranked using residual size, leverage, Cook's distance, and DFBETAs.

### Results
- Unusual-observation review rows: 25.
- Predictor-specific residual plots and the documented unusual-property concern were retained as review evidence.

### Interpretation and Limitations
- A statistical flag is not confirmation of a data error; records require domain verification before any action.

## Analysis 4: Assumption-Failure Actions and Sensitivity

### Method
Each diagnostic concern was linked to possible actions such as verification, robust inference, transformation, added terms, alternative models, or grouped resampling. A retained-versus-flagged-excluded sensitivity comparison was produced.

### Results
- Action-register rows: 5; sensitivity rows: 2.
- The automatic action for every diagnostic flag was explicitly set to none.

### Interpretation and Limitations
- Sensitivity exclusion is evidence for robustness review only; it does not authorize deleting observations.

## Analysis 5: Completion Checks and Interpretation Boundary

### Method
The notebook asserted the required diagnostic tables, plot set, action register, and sensitivity output.

### Results
- Regression diagnostics completion checks passed.
- No automatic deletion or final model decision was made.

### Interpretation and Limitations
- Diagnostic findings inform later transformations, interactions, robust methods, and model comparisons.

## Complete Artifact Register

Every generated diagnostic table and plot is listed below.

#### Table: `assumption_failure_action_register.csv`

- Artifact: `outputs/regression_diagnostics/assumption_failure_action_register.csv`
- Rows: 5
- Columns: diagnostic, possible_actions, automatic_action
- Result record: The complete table is preserved as the source artifact.

#### Table: `diagnostic_checks.csv`

- Artifact: `outputs/regression_diagnostics/diagnostic_checks.csv`
- Rows: 3
- Columns: check, statistic, p_value, interpretation
- Result record: The complete table is preserved as the source artifact.

#### Table: `diagnostic_sensitivity_analysis.csv`

- Artifact: `outputs/regression_diagnostics/diagnostic_sensitivity_analysis.csv`
- Rows: 2
- Columns: dataset, rows, rss, rmse, mean_abs_residual
- Result record: The complete table is preserved as the source artifact.

#### Plot: `full_diagnostic_plot_set.png`

- Artifact: `outputs/regression_diagnostics/full_diagnostic_plot_set.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `residual_vs_Garage Area.png`

- Artifact: `outputs/regression_diagnostics/residual_vs_Garage Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `residual_vs_Gr Liv Area.png`

- Artifact: `outputs/regression_diagnostics/residual_vs_Gr Liv Area.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `residual_vs_Overall Qual.png`

- Artifact: `outputs/regression_diagnostics/residual_vs_Overall Qual.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `residual_vs_Total Bsmt SF.png`

- Artifact: `outputs/regression_diagnostics/residual_vs_Total Bsmt SF.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `residual_vs_Year Built.png`

- Artifact: `outputs/regression_diagnostics/residual_vs_Year Built.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `standardized_residual_influence_table.csv`

- Artifact: `outputs/regression_diagnostics/standardized_residual_influence_table.csv`
- Rows: 2342
- Columns: row_index, fitted, residual, standardized_residual, studentized_residual, leverage, cooks_distance, max_abs_dfbeta, response_outlier_flag, high_leverage_flag, influential_flag
- Result record: The complete table is preserved as the source artifact.

#### Table: `unusual_observation_review.csv`

- Artifact: `outputs/regression_diagnostics/unusual_observation_review.csv`
- Rows: 25
- Columns: row_index, fitted, residual, standardized_residual, studentized_residual, leverage, cooks_distance, max_abs_dfbeta, response_outlier_flag, high_leverage_flag, influential_flag
- Result record: The complete table is preserved as the source artifact.

# Phase 6: Multicollinearity, Transformations, and Interactions

- Plan: `plan/06_multicollinearity_transformations_interactions.md`
- Notebook: `notebooks/08_Multicollinearity_Transformations_Interactions.ipynb`
- Execution status: 5 code cells executed with 0 saved errors.
- Output artifacts: 8 files in `outputs/transformations_interactions/`.
- Data treatment: transformations were diagnostics or training-only comparisons; no variable was automatically removed.

## Analysis 1: Correlation, Redundancy, and VIF

### Method
Spearman numeric correlations and auxiliary-regression VIF values were calculated for a documented numeric feature set.

### Results
- Correlation matrix artifacts: 8 rows; VIF rows: 8.
- Redundancy evidence is retained for later multicollinearity review.

### Interpretation and Limitations
- VIF is an interpretation and inference-stability diagnostic; it does not by itself establish that a variable should be removed.

## Analysis 2: Coefficient Stability and Remedy Comparison

### Method
Bootstrap coefficient variation was compared with Ridge coefficient shrinkage to show how collinearity can affect interpretation without necessarily destroying prediction.

### Results
- Stability rows: 8; Ridge remedy rows: 8.

### Interpretation and Limitations
- Ridge is recorded as a remedy comparison, not selected as the final model in this phase.

## Analysis 3: Transformations and Nonlinear Representations

### Method
Raw and log diagnostics were compared using training-only decisions. Polynomial and spline representations were evaluated on development validation data.

### Results
- Transformation decision rows: 4; polynomial/spline comparison rows: 2.
- Zero and positivity constraints were preserved explicitly for log diagnostics.

### Interpretation and Limitations
- Validation comparisons are representation evidence, not a final transformation decision.

## Analysis 4: Additive Versus Interaction Representations

### Method
An area-by-quality interaction was compared with an additive representation, with conditional summaries retained.

### Results
- Additive-versus-interaction rows: 2; conditional summary rows: 3.

### Interpretation and Limitations
- Interaction effects require later diagnostics, validation, and interpretability review before use in a final model.

## Analysis 5: Completion Checks and Interpretation Boundary

### Method
The notebook asserted creation of correlation, VIF, stability, transformation, nonlinear, interaction, and sensitivity artifacts.

### Results
- Multicollinearity, transformations, and interactions completion checks passed.
- No automatic feature removal or final-model decision was made.

### Interpretation and Limitations
- Results inform later model assessment and regularization rather than selecting a final representation alone.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `additive_vs_interaction.csv`

- Artifact: `outputs/transformations_interactions/additive_vs_interaction.csv`
- Rows: 2
- Columns: model, rss, rmse
- Result record: The complete table is preserved as the source artifact.

#### Table: `coefficient_stability_report.csv`

- Artifact: `outputs/transformations_interactions/coefficient_stability_report.csv`
- Rows: 8
- Columns: variable, coefficient_mean, coefficient_std, coefficient_min, coefficient_max
- Result record: The complete table is preserved as the source artifact.

#### Table: `interaction_conditional_summary.csv`

- Artifact: `outputs/transformations_interactions/interaction_conditional_summary.csv`
- Rows: 3
- Columns: quality_group, count, mean, median
- Result record: The complete table is preserved as the source artifact.

#### Table: `numeric_correlation_matrix.csv`

- Artifact: `outputs/transformations_interactions/numeric_correlation_matrix.csv`
- Rows: 8
- Columns: , Gr Liv Area, Year Built, Year Remod/Add, Total Bsmt SF, 1st Flr SF, Garage Cars, Garage Area, Lot Area
- Result record: The complete table is preserved as the source artifact.

#### Table: `polynomial_spline_comparison.csv`

- Artifact: `outputs/transformations_interactions/polynomial_spline_comparison.csv`
- Rows: 2
- Columns: representation, validation_rmse
- Result record: The complete table is preserved as the source artifact.

#### Table: `ridge_remedy_coefficients.csv`

- Artifact: `outputs/transformations_interactions/ridge_remedy_coefficients.csv`
- Rows: 8
- Columns: variable, ridge_coefficient
- Result record: The complete table is preserved as the source artifact.

#### Table: `transformation_decision_table.csv`

- Artifact: `outputs/transformations_interactions/transformation_decision_table.csv`
- Rows: 4
- Columns: variable, raw_validation_rmse, log_validation_rmse_positive_rows, raw_predictor_skew, log_diagnostic_only
- Result record: The complete table is preserved as the source artifact.

#### Table: `vif_report.csv`

- Artifact: `outputs/transformations_interactions/vif_report.csv`
- Rows: 8
- Columns: variable, vif, auxiliary_r2
- Result record: The complete table is preserved as the source artifact.

# Phase 7: Model Assessment, Selection, and Regularization

- Plan: `plan/07_model_assessment_selection_regularization.md`
- Notebook: `notebooks/09_Model_Assessment_Selection_Regularization.ipynb`
- Execution status: 5 code cells executed with 0 saved errors.
- Output artifacts: 6 files in `outputs/model_assessment_regularization/`.
- Data treatment: preprocessing and tuning remained inside cross-validation; the final test set was kept untouched.

## Analysis 1: Split and Resampling Design

### Method
A reproducible development/final-test split and shuffled five-fold cross-validation design were established before model comparison.

### Results
- Split specification rows: 1.
- The final test set was not used for tuning or selection.

### Interpretation and Limitations
- Generalization claims remain limited until the locked final evaluation phase.

## Analysis 2: Baseline, Selection Procedures, and Cross-Validation

### Method
A plain multiple-linear baseline was compared with constrained forward and backward educational selection using cross-validation metrics and uncertainty summaries.

### Results
- Baseline and selection rows: 7.
- Training-versus-cross-validation behavior was retained to illustrate generalization risk.

### Interpretation and Limitations
- Selection procedures are educational searches and are not final predictor decisions.

## Analysis 3: Ridge, Lasso, Elastic Net, and Coefficient Paths

### Method
Ridge, Lasso, and Elastic Net grids were tuned with preprocessing inside five-fold cross-validation. Coefficients and nonzero-feature behavior were recorded.

### Results
- Regularization tuning rows: 3; coefficient-path rows: 240.
- Standardization and tuning configuration are preserved in the notebook and MLflow run.

### Interpretation and Limitations
- Shrinkage and feature selection trade bias, variance, stability, and interpretability; no method is final here.

## Analysis 4: Bootstrap Stability and Training Versus Generalization

### Method
Development bootstrap resamples were used to summarize performance variation. Training error was explicitly separated from validation evidence.

### Results
- Bootstrap performance rows: 50; summary rows: 2.
- The final test set remained untouched.

### Interpretation and Limitations
- Bootstrap performance uncertainty describes development stability and does not replace final locked test evaluation.

## Analysis 5: Completion Checks and Interpretation Boundary

### Method
The notebook asserted split, baseline, selection, regularization, coefficient-path, bootstrap, and leakage-control outputs.

### Results
- Model assessment, selection, and regularization completion checks passed.
- No final model was locked and the final test set was not opened.

### Interpretation and Limitations
- Results support later model comparison but do not constitute final evaluation.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `baseline_selection_cross_validation.csv`

- Artifact: `outputs/model_assessment_regularization/baseline_selection_cross_validation.csv`
- Rows: 7
- Columns: model, cv_rmse_mean, cv_rmse_std, cv_mae_mean, cv_mae_std, cv_r2_mean, train_rmse_mean
- Result record: The complete table is preserved as the source artifact.

#### Table: `bootstrap_performance_stability.csv`

- Artifact: `outputs/model_assessment_regularization/bootstrap_performance_stability.csv`
- Rows: 50
- Columns: iteration, rmse_on_development, mae_on_development
- Result record: The complete table is preserved as the source artifact.

#### Table: `bootstrap_stability_summary.csv`

- Artifact: `outputs/model_assessment_regularization/bootstrap_stability_summary.csv`
- Rows: 2
- Columns: metric, mean, std, ci_low, ci_high
- Result record: The complete table is preserved as the source artifact.

#### Table: `regularization_coefficient_paths.csv`

- Artifact: `outputs/model_assessment_regularization/regularization_coefficient_paths.csv`
- Rows: 240
- Columns: model, feature, coefficient, nonzero
- Result record: The complete table is preserved as the source artifact.

#### Table: `regularization_tuning_summary.csv`

- Artifact: `outputs/model_assessment_regularization/regularization_tuning_summary.csv`
- Rows: 3
- Columns: model, best_cv_rmse, best_params, candidate_count
- Result record: The complete table is preserved as the source artifact.

#### Table: `split_resampling_specification.csv`

- Artifact: `outputs/model_assessment_regularization/split_resampling_specification.csv`
- Rows: 1
- Columns: development_rows, final_test_rows, cv_folds, random_seed, final_test_used
- Result record: The complete table is preserved as the source artifact.

# Phase 8: Dimension Reduction and Nonlinear Regression

- Plan: `plan/08_dimension_reduction_nonlinear_models.md`
- Notebook: `notebooks/10_Dimension_Reduction_Nonlinear_Models.ipynb`
- Execution status: 5 code cells executed with 0 saved errors.
- Output artifacts: 6 files in `outputs/dimension_reduction_nonlinear/`.
- Data treatment: learned transformations were fit on development data and evaluated on validation data.

## Analysis 1: Eligible Predictor Matrix and PCA

### Method
Documented numeric predictor candidates were used for standardized and unstandardized PCA. Explained variance and loadings were recorded.

### Results
- PCA explained-variance rows: 20.
- Standardized and unstandardized loading reports were generated.

### Interpretation and Limitations
- PCA components are representations of predictor variation and require loading interpretation before use.

## Analysis 2: PCR, PLS, Ridge, and Lasso Comparisons

### Method
PCR and PLS component counts were compared on a development validation split, alongside Ridge and Lasso reference models.

### Results
- Component and regularized comparison rows: 18.
- Validation metrics were used for comparison; no final model was selected.

### Interpretation and Limitations
- Dimension reduction can improve stability or reduce interpretability; the tradeoff remains model-specific.

## Analysis 3: Splines, Smoothing, and Local Regression

### Method
Spline bases and transparent local-linear smoothers were compared for `Gr Liv Area` using validation RMSE and basis-complexity records.

### Results
- Spline and local-regression comparison rows: 5.

### Interpretation and Limitations
- Smooth models can behave poorly outside the observed predictor range; extrapolation remains a documented limitation.

## Analysis 4: Additive Smooth Model and Interaction Surface

### Method
Separate spline terms were combined into a GAM-like additive smooth model and compared with an area-by-quality interaction surface.

### Results
- Additive and interaction comparison rows: 2.
- Effective basis-term complexity and validation RMSE were recorded.

### Interpretation and Limitations
- The additive model provides interpretable partial smooth terms; interaction surfaces add flexibility and complexity.

## Analysis 5: Completion Checks and Interpretation Boundary

### Method
The notebook asserted PCA, PCR, PLS, spline, smoothing, local, additive, interaction, and validation outputs.

### Results
- Dimension reduction and nonlinear regression completion checks passed.
- No final model was selected.

### Interpretation and Limitations
- Results are out-of-sample representation evidence and require later model comparison and final evaluation.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `additive_gam_interaction_comparison.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/additive_gam_interaction_comparison.csv`
- Rows: 2
- Columns: model, effective_basis_terms, validation_rmse
- Result record: The complete table is preserved as the source artifact.

#### Table: `pca_explained_variance.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/pca_explained_variance.csv`
- Rows: 20
- Columns: representation, component, explained_variance_ratio, cumulative_explained_variance
- Result record: The complete table is preserved as the source artifact.

#### Table: `pca_loadings_standardized.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/pca_loadings_standardized.csv`
- Rows: 10
- Columns: , PC1, PC2, PC3, PC4, PC5, PC6, PC7, PC8, PC9, PC10
- Result record: The complete table is preserved as the source artifact.

#### Table: `pca_loadings_unstandardized.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/pca_loadings_unstandardized.csv`
- Rows: 10
- Columns: , PC1, PC2, PC3, PC4, PC5, PC6, PC7, PC8, PC9, PC10
- Result record: The complete table is preserved as the source artifact.

#### Table: `pcr_pls_regularized_comparison.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/pcr_pls_regularized_comparison.csv`
- Rows: 18
- Columns: model, complexity, validation_rmse
- Result record: The complete table is preserved as the source artifact.

#### Table: `spline_smoothing_local_comparison.csv`

- Artifact: `outputs/dimension_reduction_nonlinear/spline_smoothing_local_comparison.csv`
- Rows: 5
- Columns: model, effective_basis_columns, validation_rmse
- Result record: The complete table is preserved as the source artifact.

# Phase 9: Tree, Ensemble, and Advanced Model Comparison

- Plan: `plan/09_tree_ensembles_model_comparison.md`
- Notebook: `notebooks/11_Tree_Ensembles_Model_Comparison.ipynb`
- Execution status: 5 code cells executed with 0 saved notebook errors.
- Output artifacts: 8 files in `outputs/tree_ensembles_comparison/`.
- Data treatment: identifiers were excluded and preprocessing remained inside comparable model pipelines.

## Analysis 1: Tree-Compatible Data and Baseline Tree

### Method
A shallow regression tree was fitted with explicit depth and minimum-leaf controls. Recursive splitting, RSS reduction, terminal nodes, and tree complexity were introduced.

### Results
- Baseline tree metric rows: 1.
- Tree structure visualization was generated.

### Interpretation and Limitations
- A shallow tree is an interpretable teaching baseline, not a final model decision.

## Analysis 2: Tree Tuning, Pruning, Bagging, and Random Forest

### Method
Tree depth and minimum leaf size were tuned through cross-validation. Bagging and random forest models were compared with controlled tree counts and feature sampling.

### Results
- Tree and ensemble tuning rows: 3.
- Comparable validation metrics were preserved.

### Interpretation and Limitations
- Complexity and variance reduction are considered alongside accuracy.

## Analysis 3: Boosting and Common Resampling Comparison

### Method
Gradient boosting was fitted with controlled learning rate, depth, estimator count, and leaf size, then compared with tree and ensemble candidates on the same development validation data.

### Results
- Advanced model comparison rows: 4.
- XGBoost and LightGBM were retained as optional extensions and were not required.

### Interpretation and Limitations
- One validation split is development evidence; uncertainty and final test evaluation remain later requirements.

## Analysis 4: Feature Importance and Interpretation Warnings

### Method
Random-forest feature importance and a one-dimensional prediction curve for `Gr Liv Area` were generated with explicit warnings about correlated predictors and extrapolation.

### Results
- Feature-importance rows: 80; prediction-curve rows: 50.
- Importance was recorded as descriptive evidence rather than a causal ranking.

### Interpretation and Limitations
- Correlated features can divide or distort importance, and prediction curves should not be extrapolated beyond observed support.

## Analysis 5: Final Model Decision Register and Completion Checks

### Method
Candidate decisions, rejection reasons, complexity, stability, interpretability, and uncertainty considerations were recorded without opening the final test set.

### Results
- Decision-register rows: 6.
- Tree, ensemble, and advanced model comparison completion checks passed.
- No final model was locked.

### Interpretation and Limitations
- Final selection requires the planned final comparison and locked test evaluation.

## Complete Artifact Register

Every generated table and plot is listed below.

#### Table: `advanced_model_comparison.csv`

- Artifact: `outputs/tree_ensembles_comparison/advanced_model_comparison.csv`
- Rows: 4
- Columns: model, validation_rmse, validation_mae, validation_r2, complexity
- Result record: The complete table is preserved as the source artifact.

#### Table: `final_model_decision_register.csv`

- Artifact: `outputs/tree_ensembles_comparison/final_model_decision_register.csv`
- Rows: 6
- Columns: candidate, decision, reason
- Result record: The complete table is preserved as the source artifact.

#### Table: `random_forest_feature_importance.csv`

- Artifact: `outputs/tree_ensembles_comparison/random_forest_feature_importance.csv`
- Rows: 80
- Columns: feature, importance
- Result record: The complete table is preserved as the source artifact.

#### Table: `random_forest_gr_liv_area_prediction_curve.csv`

- Artifact: `outputs/tree_ensembles_comparison/random_forest_gr_liv_area_prediction_curve.csv`
- Rows: 50
- Columns: Gr Liv Area, mean_prediction
- Result record: The complete table is preserved as the source artifact.

#### Plot: `random_forest_prediction_curve.png`

- Artifact: `outputs/tree_ensembles_comparison/random_forest_prediction_curve.png`
- Result record: The generated plot is preserved as the source artifact.

#### Plot: `shallow_tree_structure.png`

- Artifact: `outputs/tree_ensembles_comparison/shallow_tree_structure.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `tree_baseline_metrics.csv`

- Artifact: `outputs/tree_ensembles_comparison/tree_baseline_metrics.csv`
- Rows: 1
- Columns: model, validation_rmse, validation_mae, validation_r2, depth, min_samples_leaf
- Result record: The complete table is preserved as the source artifact.

#### Table: `tree_ensemble_tuning_comparison.csv`

- Artifact: `outputs/tree_ensembles_comparison/tree_ensemble_tuning_comparison.csv`
- Rows: 3
- Columns: model, validation_rmse, validation_mae, validation_r2, complexity
- Result record: The complete table is preserved as the source artifact.

# Phase 10: Final Evaluation and Reporting

- Plan: `plan/10_final_evaluation_reporting.md`
- Notebook: `notebooks/12_Final_Evaluation_Reporting.ipynb`
- Execution status: 6 code cells executed with 0 saved notebook errors.
- Output artifacts: 8 files in `outputs/final_evaluation/`.
- Data treatment: the final model, preprocessing, features, hyperparameters, and split were recorded before the one-time final test evaluation.

## Analysis 1: Locked Final Model and Evaluation Protocol

### Method
A Random Forest procedure was selected from development comparisons and recorded with its features, preprocessing, hyperparameters, split, seed, and identifier exclusions before opening the final test set.

### Results
- Locked model record rows: 1.
- The final test set was reserved from development decisions.

### Interpretation and Limitations
- The locked procedure is a predictive choice for this evaluation and does not establish causal effects.

## Analysis 2: Development Cross-Validation and One-Time Final Test Evaluation

### Method
The locked workflow was refit on development data, evaluated with development cross-validation, and evaluated once on the untouched final test set.

### Results
- Development cross-validation rows: 1; final-test metric rows: 1.
- The final test result was not used to tune the model.

### Interpretation and Limitations
- Any gap between cross-validation and final-test performance is reported as a generalization observation, not a reason for post-test retuning.

## Analysis 3: Final Test Error Analysis

### Method
Predictions, signed errors, absolute errors, relative errors, and largest-error records were calculated. Observed-versus-predicted and residual plots were generated.

### Results
- Final prediction/error table rows: 586.
- Largest errors remain candidates for review and are not automatically classified as data errors.

### Interpretation and Limitations
- Difficult valid observations and possible data-quality concerns must be distinguished through domain review.

## Analysis 4: Segmented Error Performance

### Method
Performance was summarized by price quartile, neighborhood, quality, sale condition, and sale year where sample support allowed.

### Results
- Segmented error rows: 45.
- Segment-level RMSE, MAE, mean error, and sample sizes were recorded.

### Interpretation and Limitations
- Segment performance describes this test sample and should not be generalized beyond the documented Ames context without further evidence.

## Analysis 5: Statistical and Predictive Conclusions

### Method
Statistical conclusions and predictive conclusions were written as separate tracks, with provenance to the final artifacts and prior observational limitations.

### Results
- Conclusion rows: 3.
- Reproducibility checklist rows: 6.

### Interpretation and Limitations
- Predictive performance does not establish that any property attribute causes sale price changes.
- Generalization is limited to the Ames, Iowa data context and the documented collection and split design.

## Analysis 6: Completion Checks and Final Boundary

### Method
The notebook asserted the locked-model record, one-time test metrics, error tables and plots, segment report, conclusions, and reproducibility checklist.

### Results
- Final evaluation and reporting completion checks passed.
- The final test set was evaluated once and is not available for further tuning.

### Interpretation and Limitations
- Further improvements require a new development cycle and must not retroactively alter this final-test result.

## Complete Artifact Register

Every generated final-evaluation table and plot is listed below.

#### Table: `development_cross_validation_metrics.csv`

- Artifact: `outputs/final_evaluation/development_cross_validation_metrics.csv`
- Rows: 1
- Columns: source, rmse_mean, rmse_std, mae_mean, mae_std, r2_mean
- Result record: The complete table is preserved as the source artifact.

#### Plot: `final_test_error_plots.png`

- Artifact: `outputs/final_evaluation/final_test_error_plots.png`
- Result record: The generated plot is preserved as the source artifact.

#### Table: `final_test_metrics.csv`

- Artifact: `outputs/final_evaluation/final_test_metrics.csv`
- Rows: 1
- Columns: source, rmse, mae, r2, n
- Result record: The complete table is preserved as the source artifact.

#### Table: `final_test_predictions_and_errors.csv`

- Artifact: `outputs/final_evaluation/final_test_predictions_and_errors.csv`
- Rows: 586
- Columns: SalePrice, Neighborhood, Overall Qual, Sale Condition, prediction, error, absolute_error, relative_absolute_error, price_quartile
- Result record: The complete table is preserved as the source artifact.

#### Table: `locked_final_model_record.csv`

- Artifact: `outputs/final_evaluation/locked_final_model_record.csv`
- Rows: 1
- Columns: model, features, numeric_preprocessing, categorical_preprocessing, n_estimators, max_features, min_samples_leaf, random_state, final_test_usage, identifiers_excluded
- Result record: The complete table is preserved as the source artifact.

#### Table: `reproducibility_limitations_checklist.csv`

- Artifact: `outputs/final_evaluation/reproducibility_limitations_checklist.csv`
- Rows: 6
- Columns: check, status
- Result record: The complete table is preserved as the source artifact.

#### Table: `segmented_error_performance.csv`

- Artifact: `outputs/final_evaluation/segmented_error_performance.csv`
- Rows: 45
- Columns: segment_variable, segment, n, rmse, mae, mean_error
- Result record: The complete table is preserved as the source artifact.

#### Table: `statistical_and_predictive_conclusions.csv`

- Artifact: `outputs/final_evaluation/statistical_and_predictive_conclusions.csv`
- Rows: 3
- Columns: track, statement, evidence
- Result record: The complete table is preserved as the source artifact.
