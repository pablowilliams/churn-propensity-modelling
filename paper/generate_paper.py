"""
Generate the academic paper PDF for the Churn Propensity Modelling project.
Uses fpdf2 to produce a formatted academic paper with embedded figures.
"""

import os
import sys
from fpdf import FPDF

# Paths
FIGURES_DIR = os.path.join(os.path.dirname(__file__), '..', 'figures')
OUTPUT_PATH = os.path.join(os.path.dirname(__file__), 'report.pdf')


class AcademicPaper(FPDF):
    def header(self):
        if self.page_no() > 1:
            self.set_font('Times', 'I', 9)
            self.cell(0, 10, 'Churn Propensity Modelling with Gradient Boosting Ensembles', align='C')
            self.ln(5)

    def footer(self):
        self.set_y(-15)
        self.set_font('Times', 'I', 9)
        self.cell(0, 10, f'Page {self.page_no()}', align='C')

    def section_title(self, title):
        self.set_font('Times', 'B', 13)
        self.ln(6)
        self.cell(0, 8, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def subsection_title(self, title):
        self.set_font('Times', 'B', 11)
        self.ln(4)
        self.cell(0, 7, title, new_x="LMARGIN", new_y="NEXT")
        self.ln(2)

    def body_text(self, text):
        self.set_font('Times', '', 11)
        self.multi_cell(0, 5.5, text)
        self.ln(2)

    def add_figure(self, path, caption, width=150):
        if os.path.exists(path):
            self.ln(4)
            x = (self.w - width) / 2
            self.image(path, x=x, w=width)
            self.ln(2)
            self.set_font('Times', 'I', 9)
            self.multi_cell(0, 4.5, caption, align='C')
            self.ln(4)


def build_paper():
    pdf = AcademicPaper()
    pdf.set_auto_page_break(auto=True, margin=20)
    pdf.add_page()

    # Title
    pdf.set_font('Times', 'B', 16)
    pdf.ln(10)
    pdf.multi_cell(0, 9, 'Predicting Customer Churn in Telecommunications:\nA Comparative Analysis of Ensemble Machine Learning Approaches\nwith Business-Oriented Evaluation', align='C')
    pdf.ln(6)
    pdf.set_font('Times', '', 11)
    pdf.cell(0, 6, 'March 2026', align='C', new_x="LMARGIN", new_y="NEXT")
    pdf.ln(10)

    # Abstract
    pdf.section_title('Abstract')
    pdf.body_text(
        'Customer churn prediction remains a central challenge in telecommunications, where the cost asymmetry '
        'between acquisition and retention makes accurate identification of at-risk customers commercially valuable. '
        'This study develops and compares Logistic Regression, Random Forest, and XGBoost classifiers on the IBM '
        'Telco Customer Churn dataset (N = 7,043), with a particular emphasis on evaluation metrics that translate '
        'directly into business outcomes: cumulative lift, calibration quality, and decile-level targeting efficiency. '
        'All models were tuned via five-fold stratified cross-validation optimising AUC-ROC, and evaluated on a '
        'held-out 20% test set. XGBoost achieved the highest discriminative performance (AUC-ROC = 0.847, '
        'Average Precision = 0.660), though the margin over Random Forest was narrow. The more operationally '
        'significant finding is that the top two risk deciles capture approximately 55% of all churners, suggesting '
        'that a targeted retention programme reaching only 20% of the customer base could intercept over half of '
        'impending attrition events. Feature importance analysis identifies contract type, tenure, and monthly charges '
        'as the dominant predictors, consistent with prior literature on subscription-based churn dynamics.'
    )

    # Introduction
    pdf.section_title('1. Introduction')
    pdf.body_text(
        'The telecommunications industry operates in a saturated market where subscriber growth has largely '
        'plateaued in developed economies. Under these conditions, customer retention becomes the primary lever '
        'for revenue stability. Industry estimates place the cost of acquiring a new customer at five to seven '
        'times the cost of retaining an existing one (Reichheld & Sasser, 1990), which means that even modest '
        'improvements in churn prediction can yield substantial financial returns. The challenge, however, is not '
        'merely to classify customers as churners or non-churners, but to produce probability estimates that are '
        'reliable enough to inform resource allocation decisions.'
    )
    pdf.body_text(
        'A retention team with a limited outreach budget needs more than a binary label. It needs a ranking: which '
        'customers should be contacted first? This reframes the problem from classification to ranking and '
        'calibration. A model that achieves high AUC-ROC but produces poorly calibrated probabilities may rank '
        'customers correctly in aggregate while assigning misleading confidence levels to individual predictions. '
        'Conversely, a well-calibrated model enables cost-benefit calculations that account for the expected value '
        'of retention interventions across different risk tiers.'
    )
    pdf.body_text(
        'This study addresses two related questions. The first concerns discriminative performance: among Logistic '
        'Regression, Random Forest, and XGBoost, which model best separates churners from non-churners in the '
        'IBM Telco Customer Churn dataset? The second is more practically oriented: how effectively can the '
        'best-performing model concentrate churners into the highest-risk deciles, and what does this imply for '
        'the design of a targeted retention campaign? The contribution is not algorithmic novelty but rather a '
        'rigorous, business-framed evaluation that connects model performance to operational deployment decisions.'
    )
    pdf.body_text(
        'The remainder of this paper is structured as follows. Section 2 reviews the relevant literature on churn '
        'prediction and the evaluation frameworks that have been applied to it. Section 3 describes the dataset, '
        'the feature engineering pipeline, and the modelling methodology. Section 4 presents the results, '
        'including both standard classification metrics and business-oriented evaluations. Section 5 discusses '
        'the implications, limitations, and directions for future work.'
    )

    # Literature Review
    pdf.section_title('2. Literature Review')
    pdf.body_text(
        'The application of machine learning to customer churn prediction has been extensively studied across '
        'telecommunications, banking, and subscription-based services. Early work relied primarily on logistic '
        'regression and decision trees (Mozer et al., 2000; Wei & Chiu, 2002), establishing that even simple '
        'models could achieve meaningful separation between churners and non-churners when supplied with '
        'appropriate features. The transition to ensemble methods marked a significant improvement in predictive '
        'performance, with Xie et al. (2009) demonstrating that Random Forest outperformed single decision trees '
        'on telecommunications churn data, and Vafeiadis et al. (2015) confirming this finding across multiple '
        'datasets while noting that the performance gap between ensemble methods and simpler baselines was '
        'often smaller than expected.'
    )
    pdf.body_text(
        'Gradient boosting methods, particularly XGBoost (Chen & Guestrin, 2016), have become the dominant '
        'approach in recent churn prediction literature. Lalwani et al. (2022) conducted a comprehensive '
        'benchmark of 14 classifiers on telecom churn data and found that XGBoost consistently ranked among '
        'the top performers, though the margin over well-tuned Random Forest was typically narrow. This finding '
        'is consistent with the broader pattern observed in tabular data benchmarks (Grinsztajn et al., 2022), '
        'where tree-based ensembles tend to outperform neural networks and the differences between specific '
        'ensemble variants are often smaller than the differences attributable to feature engineering and '
        'hyperparameter tuning.'
    )
    pdf.body_text(
        'A notable gap in much of the churn prediction literature is the disconnect between evaluation metrics '
        'and business objectives. Most studies report accuracy, precision, recall, F1-score, and AUC-ROC, but '
        'these metrics do not directly answer the question that matters most to a retention team: how many '
        'churners will we capture if we can only contact the top N% of customers? Lift and gain charts address '
        'this question explicitly (Berry & Linoff, 2004), yet they appear infrequently in the academic churn '
        'prediction literature. Verbeke et al. (2012) argued convincingly that profit-driven evaluation metrics '
        'should replace accuracy-based ones in churn modelling, proposing the Maximum Profit Criterion as an '
        'alternative to AUC-ROC. While this study does not adopt a full profit-maximisation framework, it does '
        'emphasise decile-level lift analysis as a complement to standard metrics.'
    )
    pdf.body_text(
        'The role of calibration in churn models has received comparatively little attention. Niculescu-Mizil '
        'and Caruana (2005) showed that boosting methods tend to produce poorly calibrated probabilities, '
        'while bagging methods (including Random Forest) yield better calibration out of the box. Subsequent '
        'work by Platt (1999) and Zadrozny and Elkan (2002) introduced post-hoc calibration techniques '
        '(Platt scaling and isotonic regression, respectively) that can improve calibration without sacrificing '
        'discriminative performance. In the churn prediction context, calibration quality determines whether '
        'predicted probabilities can be trusted as inputs to downstream decision-making systems, such as '
        'expected-value calculations for retention offers.'
    )
    pdf.body_text(
        'Feature engineering for churn prediction typically draws on demographic information, account '
        'characteristics, usage patterns, and service subscription details. Huang et al. (2012) emphasised '
        'the importance of tenure-related features, showing that early-lifecycle customers exhibit fundamentally '
        'different churn dynamics from long-tenured ones. De Caigny et al. (2018) explored the construction '
        'of interaction features and found that combining contract type with usage intensity improved predictive '
        'performance beyond what either feature achieved individually. The present study follows this tradition '
        'by engineering features that capture business-relevant patterns, including service bundling intensity '
        'and a contract vulnerability indicator.'
    )

    # Methodology
    pdf.section_title('3. Methodology')

    pdf.subsection_title('3.1 Dataset')
    pdf.body_text(
        'The IBM Telco Customer Churn dataset contains records for 7,043 customers of a fictional '
        'telecommunications company. Each record includes 21 attributes covering demographic information '
        '(gender, senior citizen status, partner and dependent status), account information (tenure in months, '
        'contract type, payment method, paperless billing, monthly charges, total charges), and service '
        'subscriptions (phone service, multiple lines, internet service type, online security, online backup, '
        'device protection, tech support, streaming TV, streaming movies). The binary target variable indicates '
        'whether the customer churned during the observation period.'
    )
    pdf.body_text(
        'The dataset exhibits a moderate class imbalance, with 26.5% of customers labelled as churners and '
        '73.5% as retained. This imbalance is not severe enough to require aggressive resampling strategies, '
        'but it does render accuracy misleading as a standalone metric: a naive classifier predicting all '
        'customers as non-churners would achieve 73.5% accuracy while providing zero operational value. '
        'Data cleaning was minimal. The TotalCharges column contained 11 blank entries corresponding to '
        'customers with zero tenure (brand-new subscribers); these were imputed as zero.'
    )

    pdf.subsection_title('3.2 Feature Engineering')
    pdf.body_text(
        'Beyond encoding the raw features (binary mapping for yes/no variables, one-hot encoding for multi-class '
        'categoricals), six engineered features were constructed to capture patterns that the raw features do not '
        'express directly. Average monthly spend was computed as the ratio of total charges to tenure, providing '
        'a normalised spending intensity measure. A tenure bucket variable discretised the continuous tenure into '
        'five bins (0-6, 6-12, 12-24, 24-48, 48-72 months) to capture the non-linear early-churn pattern observed '
        'in the exploratory analysis. The number of subscribed services was summed across the six optional service '
        'categories to proxy for customer engagement depth. A high-value flag identified customers in the top '
        'quartile of monthly charges with tenure exceeding 24 months. A vulnerability indicator flagged '
        'month-to-month contract holders with zero optional services. Finally, a charge-per-service ratio divided '
        'monthly charges by the number of services to approximate perceived value for money.'
    )

    pdf.subsection_title('3.3 Model Training and Tuning')
    pdf.body_text(
        'The dataset was split into training (80%, N = 5,634) and test (20%, N = 1,409) sets using stratified '
        'sampling to preserve the class distribution. Continuous features were standardised using z-score '
        'normalisation for the Logistic Regression model; tree-based models received unscaled features. '
        'Hyperparameter tuning was performed via five-fold stratified cross-validation using GridSearchCV, '
        'optimising for AUC-ROC in all cases.'
    )
    pdf.body_text(
        'Logistic Regression was trained with both L1 and L2 regularisation across a range of regularisation '
        'strengths (C = 0.001 to 10), with balanced class weights to account for the imbalance. Random Forest '
        'was tuned over the number of trees (200, 400), maximum depth (8, 12, 16), minimum samples per split '
        '(5, 10), and minimum samples per leaf (2, 4), also with balanced class weights. XGBoost was tuned over '
        'the number of boosting rounds (200, 400), maximum depth (4, 6, 8), learning rate (0.01, 0.05, 0.1), '
        'with subsample and column sample ratios fixed at 0.8 and scale_pos_weight set to the inverse class '
        'frequency ratio. The test set was touched only once, after all tuning decisions had been finalised.'
    )

    pdf.subsection_title('3.4 Evaluation Framework')
    pdf.body_text(
        'Models were evaluated on six metrics spanning different evaluation perspectives. AUC-ROC and Average '
        'Precision assess discriminative performance across all possible decision thresholds. Brier score '
        'quantifies calibration quality as the mean squared difference between predicted probabilities and '
        'actual outcomes. Precision, recall, and F1-score at the default 0.5 threshold provide a snapshot of '
        'classification performance at a specific operating point. Beyond these standard metrics, cumulative '
        'lift and gain charts were constructed to evaluate the operational efficiency of risk-based targeting. '
        'Calibration curves were plotted to assess whether predicted probabilities correspond to observed '
        'frequencies across the probability range.'
    )

    # Results
    pdf.section_title('4. Results and Analysis')

    pdf.subsection_title('4.1 Model Comparison')
    pdf.body_text(
        'Table 1 presents the test set performance of all models. XGBoost achieved the highest AUC-ROC '
        '(0.847) and Average Precision (0.660), followed closely by Random Forest (AUC-ROC = 0.847, '
        'AP = 0.657) and Logistic Regression (AUC-ROC = 0.845, AP = 0.653). The performance differences '
        'between models are remarkably small, with less than 0.003 AUC-ROC separating the best from the '
        'worst. This suggests that, for this dataset and feature set, the choice of algorithm matters less '
        'than the quality of feature engineering and the appropriateness of the evaluation framework.'
    )

    pdf.add_figure(
        os.path.join(FIGURES_DIR, 'roc_curves.png'),
        'Figure 1. ROC curves for all models. The curves are nearly overlapping, reflecting the narrow '
        'performance gap between classifiers.',
        width=130
    )

    pdf.body_text(
        'The ROC curves in Figure 1 confirm the tight clustering of model performance. All models achieve '
        'strong separation in the low false-positive-rate region (FPR < 0.3), which is the operationally '
        'relevant zone for a retention team that can only contact a fraction of the customer base. The '
        'convergence of the curves in the high-FPR region indicates that the models agree on which customers '
        'are clearly non-churners and differ mainly in their handling of ambiguous cases near the decision '
        'boundary.'
    )

    pdf.body_text(
        'Random Forest achieved the lowest Brier score (0.157), indicating the best calibration among the '
        'models tested. This is consistent with the findings of Niculescu-Mizil and Caruana (2005), who '
        'observed that bagging ensembles tend to produce better-calibrated probabilities than boosting methods. '
        'XGBoost, despite achieving the highest AUC-ROC, had a slightly higher Brier score (0.163), suggesting '
        'a modest calibration penalty associated with the boosting procedure.'
    )

    pdf.subsection_title('4.2 Feature Importance')
    pdf.body_text(
        'The XGBoost feature importance ranking, shown in Figure 2, reveals a clear hierarchy of predictive '
        'signal. Contract type emerges as the single most important feature, which aligns with the exploratory '
        'finding that month-to-month customers churn at approximately 42% compared to under 5% for those on '
        'two-year contracts. Tenure and monthly charges occupy the next tier of importance, confirming the '
        'well-documented pattern that early-lifecycle customers and those with higher bills are more vulnerable '
        'to attrition.'
    )

    pdf.add_figure(
        os.path.join(FIGURES_DIR, 'feature_importance.png'),
        'Figure 2. Top 15 features by XGBoost gain-based importance. Contract type, tenure, and monthly '
        'charges dominate the signal.',
        width=140
    )

    pdf.body_text(
        'Among the engineered features, the number of subscribed services and the charge-per-service ratio '
        'both appear in the top 15, suggesting that the feature engineering pipeline captured patterns beyond '
        'what the raw features expressed. The vulnerability indicator (month-to-month contract with zero '
        'optional services) also contributed, though its importance was lower than the individual components '
        'from which it was constructed. This is expected behaviour for tree-based models, which can learn '
        'interaction effects implicitly and therefore benefit less from explicitly constructed interactions '
        'than linear models would.'
    )

    pdf.subsection_title('4.3 Lift and Gain Analysis')
    pdf.body_text(
        'The cumulative gain chart (Figure 3) provides the most operationally relevant evaluation. Across '
        'all models, the top 20% of customers ranked by predicted churn probability capture approximately '
        '55% of all actual churners. This represents a lift of roughly 2.7 times over random selection, '
        'meaning that a targeted retention programme reaching one-fifth of the customer base would intercept '
        'nearly three times as many churners as an untargeted programme of the same size.'
    )

    pdf.add_figure(
        os.path.join(FIGURES_DIR, 'lift_gain_chart.png'),
        'Figure 3. Cumulative gain (left) and lift (right) charts. The top 20% of risk-ranked customers '
        'capture over half of all churners.',
        width=150
    )

    pdf.body_text(
        'The practical implication is significant. If the average customer lifetime value is, say, $2,000 '
        'and a retention offer costs $50 per customer, then a blanket campaign targeting all 7,043 customers '
        'would cost $352,150 to prevent an estimated 1,869 churn events. A targeted campaign reaching only '
        'the top 20% (1,409 customers) would cost $70,450 while still intercepting roughly 1,028 of those '
        'churners. The cost per prevented churn drops from approximately $189 to $69, assuming a 100% '
        'intervention success rate. In practice, the success rate would be lower, but the relative efficiency '
        'gain from targeting persists across any reasonable assumption.'
    )

    pdf.subsection_title('4.4 Calibration')
    pdf.body_text(
        'The calibration curves reveal differences in probability reliability across models. Random Forest '
        'produces the most well-calibrated probabilities, with predicted values closely tracking observed '
        'frequencies across the probability range. Logistic Regression shows slight overconfidence in the '
        'mid-range probabilities (0.3 to 0.6), predicting higher churn probabilities than observed. '
        'XGBoost exhibits a characteristic S-shaped deviation, underestimating probabilities at the extremes '
        'and overestimating them in the middle range. This pattern is consistent with known properties of '
        'boosting algorithms and could be mitigated through post-hoc calibration using Platt scaling or '
        'isotonic regression.'
    )

    pdf.add_figure(
        os.path.join(FIGURES_DIR, 'calibration_curves.png'),
        'Figure 4. Calibration curves. Random Forest (Brier = 0.157) shows the best alignment with the '
        'perfect calibration diagonal.',
        width=120
    )

    pdf.subsection_title('4.5 Decile Analysis')
    pdf.body_text(
        'The decile-level breakdown of XGBoost predictions provides granular insight into model behaviour '
        'across the risk spectrum. The highest-risk decile (decile 10) contains customers with a predicted '
        'churn probability exceeding 70% and an observed churn rate of approximately 80%. The lowest-risk '
        'decile (decile 1) has a predicted churn probability below 5% and an observed churn rate near 2%. '
        'The monotonic increase in observed churn rates across deciles confirms that the model is ranking '
        'customers in a commercially meaningful order.'
    )

    pdf.add_figure(
        os.path.join(FIGURES_DIR, 'decile_analysis.png'),
        'Figure 5. Decile-level churn rate (left) and cumulative churner capture (right) for the XGBoost model.',
        width=150
    )

    # Discussion
    pdf.section_title('5. Discussion')
    pdf.body_text(
        'The results of this study are broadly consistent with the existing literature on churn prediction '
        'in telecommunications. The finding that ensemble methods outperform Logistic Regression aligns with '
        'Vafeiadis et al. (2015) and Lalwani et al. (2022), though the magnitude of improvement is smaller '
        'than some prior studies have reported. This may reflect the relatively modest feature space (27 '
        'features after engineering) and the absence of behavioural or temporal usage data, which would '
        'likely provide stronger signal in a production setting.'
    )
    pdf.body_text(
        'The narrow performance gap between models deserves emphasis. With less than 0.003 AUC-ROC '
        'separating XGBoost from Logistic Regression, the practical difference between a sophisticated '
        'gradient boosting ensemble and a regularised linear model is negligible for this dataset. This '
        'suggests that the feature engineering and problem framing contribute more to predictive quality '
        'than the choice of algorithm, a finding that echoes the broader observation by Domingos (2012) '
        'that feature engineering is often the single most important determinant of model performance '
        'in applied machine learning.'
    )
    pdf.body_text(
        'The tension between discriminative performance and calibration quality presents an interesting '
        'trade-off for deployment. XGBoost achieves the best AUC-ROC but the worst calibration among the '
        'ensemble methods. If the deployment use case requires only ranking (i.e., sorting customers from '
        'highest to lowest risk), then XGBoost is the clear choice. If the use case requires trustworthy '
        'probability estimates for expected-value calculations or Kelly-style resource allocation, then '
        'Random Forest may be preferable despite its marginally lower discriminative performance, or '
        'post-hoc calibration should be applied to the XGBoost outputs.'
    )
    pdf.body_text(
        'The lift analysis reveals that the models concentrate predictive value in the upper deciles, which '
        'is the regime that matters most for practical deployment. A retention team operating with a limited '
        'budget should focus exclusively on the top two or at most the top four deciles, where the lift over '
        'random selection is highest. Below the fifth decile, the marginal value of each additional customer '
        'contacted diminishes rapidly, and the retention budget is better spent on improving the quality of '
        'the intervention itself rather than expanding its reach.'
    )

    pdf.subsection_title('5.1 Limitations')
    pdf.body_text(
        'Several limitations qualify the conclusions drawn from this analysis. The dataset is cross-sectional, '
        'capturing a single snapshot of customer status without temporal dynamics. In practice, churn propensity '
        'evolves over time in response to service interactions, billing events, and competitor offers. A '
        'production model would benefit from longitudinal features such as usage trend slopes, complaint '
        'frequency trajectories, and service downgrade histories, none of which are available in this dataset.'
    )
    pdf.body_text(
        'The binary churn label also obscures important distinctions. Voluntary churn (a customer actively '
        'choosing to leave due to dissatisfaction or a better offer) and involuntary churn (account '
        'termination due to payment failure) have fundamentally different causes and require different '
        'interventions. Conflating them into a single target variable likely introduces noise that limits '
        'model performance and may produce misleading feature importance rankings.'
    )
    pdf.body_text(
        'The absence of a cost-sensitive evaluation framework is another limitation. While the lift analysis '
        'provides a first-order approximation of targeting efficiency, it does not account for the heterogeneity '
        'of customer lifetime values or the variable cost and success probability of retention interventions. '
        'A more complete analysis would frame model selection as an optimisation over expected profit rather '
        'than AUC-ROC, following the approach proposed by Verbeke et al. (2012).'
    )
    pdf.body_text(
        'Finally, the dataset originates from a single (fictional) telecommunications provider, which limits '
        'generalisability. Churn patterns vary substantially across markets, regulatory environments, and '
        'competitive landscapes. The specific feature importances and model rankings observed here should '
        'not be assumed to transfer to other contexts without revalidation.'
    )

    # Conclusion
    pdf.section_title('6. Concluding Remarks')
    pdf.body_text(
        'This study has demonstrated that customer churn in the IBM Telco dataset is predictable to a '
        'commercially useful degree using standard ensemble machine learning methods. XGBoost achieved the '
        'strongest discriminative performance, though the margin over simpler alternatives was modest. The '
        'more practically significant finding is the lift analysis: targeting the top 20% of risk-ranked '
        'customers captures over half of all churners, enabling a retention programme that is roughly three '
        'times more efficient than untargeted outreach.'
    )
    pdf.body_text(
        'The results suggest two priorities for future work. The first is the incorporation of temporal '
        'and behavioural features, which would likely provide stronger predictive signal than the static '
        'account characteristics available in this dataset. The second is the development of a cost-sensitive '
        'evaluation framework that accounts for customer lifetime value heterogeneity and intervention '
        'economics, enabling model selection to be framed as a profit-maximisation problem rather than a '
        'classification accuracy problem.'
    )
    pdf.body_text(
        'For practitioners deploying churn models in production, the key takeaway is that the evaluation '
        'framework matters at least as much as the model itself. A well-calibrated model with business-oriented '
        'evaluation (lift, gain, decile analysis) will deliver more value than a marginally higher-AUC model '
        'evaluated only on standard classification metrics. The gap between a model that performs well on a '
        'Kaggle leaderboard and one that performs well in a boardroom is, ultimately, a gap in evaluation, '
        'not in prediction.'
    )

    # References
    pdf.section_title('References')
    pdf.set_font('Times', '', 10)

    refs = [
        'Berry, M. J. A., & Linoff, G. S. (2004). Data mining techniques: For marketing, sales, and customer relationship management (2nd ed.). Wiley.',
        'Chen, T., & Guestrin, C. (2016). XGBoost: A scalable tree boosting system. Proceedings of the 22nd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 785-794.',
        'De Caigny, A., Coussement, K., & De Bock, K. W. (2018). A new hybrid classification algorithm for customer churn prediction based on logistic regression and decision trees. European Journal of Operational Research, 269(2), 760-772.',
        'Domingos, P. (2012). A few useful things to know about machine learning. Communications of the ACM, 55(10), 78-87.',
        'Grinsztajn, L., Oyallon, E., & Varoquaux, G. (2022). Why do tree-based models still outperform deep learning on typical tabular data? Advances in Neural Information Processing Systems, 35, 507-520.',
        'Huang, B., Kechadi, M. T., & Buckley, B. (2012). Customer churn prediction in telecommunications. Expert Systems with Applications, 39(1), 1414-1425.',
        'Lalwani, P., Mishra, M. K., Chadha, J. S., & Sethi, P. (2022). Customer churn prediction system: A machine learning approach. Computing, 104(2), 271-294.',
        'Mozer, M. C., Wolniewicz, R., Grimes, D. B., Johnson, E., & Kaushansky, H. (2000). Predicting subscriber dissatisfaction and improving retention in the wireless telecommunications industry. IEEE Transactions on Neural Networks, 11(3), 690-696.',
        'Niculescu-Mizil, A., & Caruana, R. (2005). Predicting good probabilities with supervised learning. Proceedings of the 22nd International Conference on Machine Learning, 625-632.',
        'Platt, J. C. (1999). Probabilistic outputs for support vector machines and comparisons to regularized likelihood methods. Advances in Large Margin Classifiers, 10(3), 61-74.',
        'Reichheld, F. F., & Sasser, W. E. (1990). Zero defections: Quality comes to services. Harvard Business Review, 68(5), 105-111.',
        'Vafeiadis, T., Diamantaras, K. I., Sarigiannidis, G., & Chatzisavvas, K. C. (2015). A comparison of machine learning techniques for customer churn prediction. Simulation Modelling Practice and Theory, 55, 1-9.',
        'Verbeke, W., Dejaeger, K., Martens, D., Hur, J., & Baesens, B. (2012). New insights into churn prediction in the telecommunication sector: A profit driven data mining approach. European Journal of Operational Research, 218(1), 211-229.',
        'Wei, C. P., & Chiu, I. T. (2002). Turning telecommunications call details to churn prediction: A data mining approach. Expert Systems with Applications, 23(1), 11-20.',
        'Xie, Y., Li, X., Ngai, E. W. T., & Ying, W. (2009). Customer churn prediction using improved balanced random forests. Expert Systems with Applications, 36(3), 5445-5449.',
        'Zadrozny, B., & Elkan, C. (2002). Transforming classifier scores into accurate multiclass probability estimates. Proceedings of the 8th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 694-699.',
    ]

    for ref in refs:
        pdf.multi_cell(0, 4.5, ref)
        pdf.ln(2)

    pdf.output(OUTPUT_PATH)
    print(f'Paper saved to {OUTPUT_PATH}')
    print(f'Total pages: {pdf.page_no()}')


if __name__ == '__main__':
    build_paper()
