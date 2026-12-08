"""مولّد تلقائياً — مكتبة pepq لـ APL.

مكتبة pepq للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pepq، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PEPQ_FUNCS = {
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد": "pepq.data.config.PreprocessorConfig",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_إلى_قاموس": "pepq.data.config.PreprocessorConfig.to_dict",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_بويلد_ستيبس": "pepq.data.config.PreprocessorConfig.build_steps",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_ديدوب": "pepq.data.config.PreprocessorConfig.set_dedup",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_ريتورن_داتافرام": "pepq.data.config.PreprocessorConfig.set_return_dataframe",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_سكالير": "pepq.data.config.PreprocessorConfig.set_scaler",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_فاريانك": "pepq.data.config.PreprocessorConfig.set_variance",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_فاليدات": "pepq.data.config.PreprocessorConfig.validate",
    "بيبق_بيانات_إعداد_بريبروسيسور_إعداد_فروم_قاموس": "pepq.data.config.PreprocessorConfig.from_dict",
    "بيبق_بيانات_إعداد_ديدوب_إعداد": "pepq.data.config.DedupConfig",
    "بيبق_بيانات_إعداد_ديدوب_إعداد_إلى_قاموس": "pepq.data.config.DedupConfig.to_dict",
    "بيبق_بيانات_إعداد_ديدوب_إعداد_ضبط_احذف_روس": "pepq.data.config.DedupConfig.set_remove_rows",
    "بيبق_بيانات_إعداد_ديدوب_إعداد_ضبط_احذف_كولومنس": "pepq.data.config.DedupConfig.set_remove_columns",
    "بيبق_بيانات_إعداد_سكالير_إعداد": "pepq.data.config.ScalerConfig",
    "بيبق_بيانات_إعداد_سكالير_إعداد_إلى_قاموس": "pepq.data.config.ScalerConfig.to_dict",
    "بيبق_بيانات_إعداد_سكالير_إعداد_ضبط_سكالير": "pepq.data.config.ScalerConfig.set_scaler",
    "بيبق_بيانات_إعداد_فاريانك_إعداد": "pepq.data.config.VarianceConfig",
    "بيبق_بيانات_إعداد_فاريانك_إعداد_إلى_قاموس": "pepq.data.config.VarianceConfig.to_dict",
    "بيبق_بيانات_إعداد_فاريانك_إعداد_ضبط_ثريشولد": "pepq.data.config.VarianceConfig.set_threshold",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور": "pepq.data.preprocessor.DataPreprocessor",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ترانسفورم": "pepq.data.preprocessor.DataPreprocessor.transform",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ترانسفورم_دف": "pepq.data.preprocessor.DataPreprocessor.transform_df",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_جلب_فيتور_ناميس_اوت": "pepq.data.preprocessor.DataPreprocessor.get_feature_names_out",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_سوماري": "pepq.data.preprocessor.DataPreprocessor.summary",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ضبط_إعداد": "pepq.data.preprocessor.DataPreprocessor.set_config",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فروم_إعداد": "pepq.data.preprocessor.DataPreprocessor.from_config",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت": "pepq.data.preprocessor.DataPreprocessor.fit",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت_بريديكت": "pepq.data.preprocessor.DataPreprocessor.fit_predict",
    "بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت_ترانسفورم": "pepq.data.preprocessor.DataPreprocessor.fit_transform",
    "بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين": "pepq.data.display.NiceDisplayMixin",
    "بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين_إلى_قاموس": "pepq.data.display.NiceDisplayMixin.to_dict",
    "بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين_هيلب": "pepq.data.display.NiceDisplayMixin.help",
    "بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب": "pepq.data.steps.RemoveDuplicatesStep",
    "بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_ترانسفورم": "pepq.data.steps.RemoveDuplicatesStep.transform",
    "بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_فيت": "pepq.data.steps.RemoveDuplicatesStep.fit",
    "بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_فيت_ترانسفورم": "pepq.data.steps.RemoveDuplicatesStep.fit_transform",
    "بيبق_بيانات_ستيبس_سكالير_ستيب": "pepq.data.steps.ScalerStep",
    "بيبق_بيانات_ستيبس_سكالير_ستيب_ترانسفورم": "pepq.data.steps.ScalerStep.transform",
    "بيبق_بيانات_ستيبس_سكالير_ستيب_فيت": "pepq.data.steps.ScalerStep.fit",
    "بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب": "pepq.data.steps.VarianceFilterStep",
    "بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب_ترانسفورم": "pepq.data.steps.VarianceFilterStep.transform",
    "بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب_فيت": "pepq.data.steps.VarianceFilterStep.fit",
    "بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت": "pepq.data.feature_importance.FeatureImportanceReport",
    "بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_بلوت_كل": "pepq.data.feature_importance.FeatureImportanceReport.plot_all",
    "بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_بلوت_يمبورتانك": "pepq.data.feature_importance.FeatureImportanceReport.plot_importance",
    "بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_فيت": "pepq.data.feature_importance.FeatureImportanceReport.fit",
    "بيبق_بيبق_بيب_Q": "pepq.pepq.PepQ",
    "بيبق_بيبق_بيب_Q_ارتيفاكتس": "pepq.pepq.PepQArtifacts",
    "بيبق_بيبق_بيب_Q_بريديكت": "pepq.pepq.PepQ.predict",
    "بيبق_بيبق_بيب_Q_بريديكت_كونفيدينت": "pepq.pepq.PepQ.predict_confident",
    "بيبق_بيبق_بيب_Q_بويلد_ادكونفورمال": "pepq.pepq.PepQ.build_adconformal",
    "بيبق_بيبق_بيب_Q_بويلد_بريبروسيسور": "pepq.pepq.PepQ.build_preprocessor",
    "بيبق_بيبق_بيب_Q_بويلد_داتافرام": "pepq.pepq.PepQ.build_dataframe",
    "بيبق_بيبق_بيب_Q_بويلد_موديل": "pepq.pepq.PepQ.build_model",
    "بيبق_بيبق_بيب_Q_بيك_وبيراتينج_بوينت": "pepq.pepq.PepQ.pick_operating_point",
    "بيبق_بيبق_بيب_Q_ترانسفورم": "pepq.pepq.PepQ.transform",
    "بيبق_بيبق_بيب_Q_جلب_X": "pepq.pepq.PepQ.get_X",
    "بيبق_بيبق_بيب_Q_جلب_كسي": "pepq.pepq.PepQ.get_xy",
    "بيبق_بيبق_بيب_Q_حمّل": "pepq.pepq.PepQ.load",
    "بيبق_بيبق_بيب_Q_ساف": "pepq.pepq.PepQ.save",
    "بيبق_بيبق_بيب_Q_سكان_ويدث_تراديوف": "pepq.pepq.PepQ.scan_width_tradeoff",
    "بيبق_بيبق_بيب_Q_ضبط_افتراضي_ثريشولد": "pepq.pepq.PepQ.set_default_threshold",
    "بيبق_بيبق_بيب_Q_فيت": "pepq.pepq.PepQ.fit",
    "بيبق_بيبق_بيب_Q_كاليبرات_ثريشولد": "pepq.pepq.PepQ.calibrate_threshold",
    "بيبق_بيبق_بيب_Q_كومباكت": "pepq.pepq.PepQ.compact",
    "بيبق_بيبق_بيب_Q_ماك_افتراضي_بريبروسيسور_كفج": "pepq.pepq.PepQ.make_default_preprocessor_cfg",
    "بيبق_بيبق_بيب_Q_نورماليز_تراديوف_دف": "pepq.pepq.PepQ.normalize_tradeoff_df",
    "بيبق_بيبق_بيب_Q_هيلب": "pepq.pepq.PepQ.help",
    "بيبق_بيبق_بيب_Q_ينسور_تراديوف": "pepq.pepq.PepQ.ensure_tradeoff",
    "بيبق_بيبق_بيك_ثريشولد": "pepq.pepq.pick_threshold",
    "بيبق_بيبق_تراديوف_كويرسير": "pepq.pepq.TradeoffCoercer",
    "بيبق_بيبق_تراديوف_كويرسير_فروم_اتر": "pepq.pepq.TradeoffCoercer.from_attr",
    "بيبق_بيبق_تراديوف_كويرسير_فروم_تسلسل": "pepq.pepq.TradeoffCoercer.from_sequence",
    "بيبق_بيبق_تراديوف_كويرسير_فروم_مابينج": "pepq.pepq.TradeoffCoercer.from_mapping",
    "بيبق_بيبق_تراديوف_كويرسير_فروم_نومبي": "pepq.pepq.TradeoffCoercer.from_numpy",
    "بيبق_بيبق_تراديوف_كويرسير_كويرك": "pepq.pepq.TradeoffCoercer.coerce",
    "بيبق_بيبق_تراديوف_نورماليزير": "pepq.pepq.TradeoffNormalizer",
    "بيبق_بيبق_تراديوف_نورماليزير_نورماليز": "pepq.pepq.TradeoffNormalizer.normalize",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال": "pepq.calibration.ad_conformal.ADConformal",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_بريديكت": "pepq.calibration.ad_conformal.ADConformal.predict",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_بريديكت_كونفيدينت_ويث_ثريشولد": "pepq.calibration.ad_conformal.ADConformal.predict_confident_with_threshold",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_سكان_ويدث_تراديوف": "pepq.calibration.ad_conformal.ADConformal.scan_width_tradeoff",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_فيت": "pepq.calibration.ad_conformal.ADConformal.fit",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_ويدث_سكور": "pepq.calibration.ad_conformal.ADConformal.width_score",
    "بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_ين_دومين": "pepq.calibration.ad_conformal.ADConformal.in_domain",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور": "pepq.model.regression.DockQRegressor",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_بريديكت": "pepq.model.regression.DockQRegressor.predict",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_بريديكت_ويث_ينتيرفال": "pepq.model.regression.DockQRegressor.predict_with_interval",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_ضبط_سكور_ريكويست": "pepq.model.regression.DockQRegressor.set_score_request",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_ضبط_فيت_ريكويست": "pepq.model.regression.DockQRegressor.set_fit_request",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_فيت": "pepq.model.regression.DockQRegressor.fit",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_فيت_بريديكت": "pepq.model.regression.DockQRegressor.fit_predict",
    "بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_يفالوات": "pepq.model.regression.DockQRegressor.evaluate",
    "بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير": "pepq.model.feature_engineer.FeatureEngineer",
    "بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_ترانسفورم": "pepq.model.feature_engineer.FeatureEngineer.transform",
    "بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_فيت": "pepq.model.feature_engineer.FeatureEngineer.fit",
    "بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_فيت_ترانسفورم": "pepq.model.feature_engineer.FeatureEngineer.fit_transform",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير": "pepq.model.classification.DockQClassifier",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت": "pepq.model.classification.DockQClassifier.predict",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت_بروبا": "pepq.model.classification.DockQClassifier.predict_proba",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت_ويث_كونفيدينك": "pepq.model.classification.DockQClassifier.predict_with_confidence",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_ضبط_سكور_ريكويست": "pepq.model.classification.DockQClassifier.set_score_request",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_ضبط_فيت_ريكويست": "pepq.model.classification.DockQClassifier.set_fit_request",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_فيت": "pepq.model.classification.DockQClassifier.fit",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_فيت_بريديكت": "pepq.model.classification.DockQClassifier.fit_predict",
    "بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_يفالوات_سيليكتيف": "pepq.model.classification.DockQClassifier.evaluate_selective",
    "بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور": "pepq.model.multi_model.MultiModelRepeatedRegressor",
    "بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_راو_بريديكتيونس_دف": "pepq.model.multi_model.MultiModelRepeatedRegressor.raw_predictions_df",
    "بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_ساف_راو_بريديكتيونس_كسف": "pepq.model.multi_model.MultiModelRepeatedRegressor.save_raw_predictions_csv",
    "بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_فيت": "pepq.model.multi_model.MultiModelRepeatedRegressor.fit",
    "بيبق_موديل_هيلبيرس_يملك_مابي_ريجريسيون": "pepq.model.helpers.has_mapie_regression",
    "بيبق_موديل_هيلبيرس_يملك_مابي_كلاسيفيكاتيون": "pepq.model.helpers.has_mapie_classification",
    "بيبق_ميتريكس_بلوت_ريجريسيون_بلوت_ريجريسيون_ريبورت": "pepq.metrics.plot_regression.plot_regression_report",
    "بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت": "pepq.metrics.plot_regression.RegressionReport",
    "بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_بلوت": "pepq.metrics.plot_regression.RegressionReport.plot",
    "بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_ضبط_ين_دومين": "pepq.metrics.plot_regression.RegressionReport.set_in_domain",
    "بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_فروم_اريس": "pepq.metrics.plot_regression.RegressionReport.from_arrays",
    "بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_فروم_داتافرام": "pepq.metrics.plot_regression.RegressionReport.from_dataframe",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_بلوت_كلاسيفيكاتيون_ريبورت": "pepq.metrics.plot_classification.plot_classification_report",
    "بيبق_ميتريكس_ميتريكس_إلى_جسون_سيرياليزابل": "pepq.metrics.metrics.to_json_serializable",
    "بيبق_ميتريكس_ميتريكس_ريجريسيون_ريبورت_دف": "pepq.metrics.metrics.regression_report_df",
    "بيبق_ميتريكس_ميتريكس_ريجريسيون_ريبورت_قاموس": "pepq.metrics.metrics.regression_report_dict",
    "بيبق_ميتريكس_ميتريكس_ريجريسيون_كف_سوماري": "pepq.metrics.metrics.regression_cv_summary",
    "بيبق_ميتريكس_ميتريكس_فرّغ_ريبورت_إلى_جسون": "pepq.metrics.metrics.dump_report_to_json",
    "بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_ريبورت_دف": "pepq.metrics.metrics.classification_report_df",
    "بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_ريبورت_قاموس": "pepq.metrics.metrics.classification_report_dict",
    "بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_كف_سوماري": "pepq.metrics.metrics.classification_cv_summary",
    "بيبق_ميتريكس_ميتريكس_ميتريكس_كالكولاتور": "pepq.metrics.metrics.MetricsCalculator",
    "بيبق_ميتريكس_ميتريكس_ميتريكس_كالكولاتور_فيت": "pepq.metrics.metrics.MetricsCalculator.fit",
    "بيبق_يدا_أساس_أساس_EDA": "pepq.eda.base.BaseEDA",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_بكا": "pepq.eda.base.BaseEDA.plot_pca",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_بيرويس": "pepq.eda.base.BaseEDA.plot_pairwise",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_ديستريبوتيونس": "pepq.eda.base.BaseEDA.plot_distributions",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_كور_كلوستيرماب": "pepq.eda.base.BaseEDA.plot_corr_clustermap",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_كوريلاتيون_تريانجل": "pepq.eda.base.BaseEDA.plot_correlation_triangle",
    "بيبق_يدا_أساس_أساس_EDA_بلوت_هيكسبين": "pepq.eda.base.BaseEDA.plot_hexbin",
    "بيبق_يدا_أساس_أساس_EDA_ديتيكت_اوتليرس_يقر": "pepq.eda.base.BaseEDA.detect_outliers_iqr",
    "بيبق_يدا_أساس_أساس_EDA_ضبط_فيتور_يمبورتانك": "pepq.eda.base.BaseEDA.set_feature_importance",
    "بيبق_يدا_أساس_أساس_EDA_ضبط_فيتور_يمبورتانك_فروم_موديل": "pepq.eda.base.BaseEDA.set_feature_importance_from_model",
    "بيبق_يدا_أساس_أساس_EDA_كومبوت_باسيك_إحصاءات": "pepq.eda.base.BaseEDA.compute_basic_stats",
    "بيبق_يدا_أساس_أساس_EDA_كومبوت_جمّع_إحصاءات": "pepq.eda.base.BaseEDA.compute_group_stats",
    "بيبق_يدا_أساس_أساس_EDA_كومبوت_كوريلاتيونس": "pepq.eda.base.BaseEDA.compute_correlations",
    "بيبق_يدا_أساس_أساس_EDA_كومبوت_ميسينج_سوماري": "pepq.eda.base.BaseEDA.compute_missing_summary",
    "بيبق_يدا_بيب_يدا_بيب_EDA": "pepq.eda.pep_eda.PepEDA",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ثريشولد_ميتريكس": "pepq.eda.pep_eda.PepEDA.plot_threshold_metrics",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_روك_بر": "pepq.eda.pep_eda.PepEDA.plot_roc_pr",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ريسيدوالس": "pepq.eda.pep_eda.PepEDA.plot_residuals",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_فيتور_تارجيت_جريد": "pepq.eda.pep_eda.PepEDA.plot_feature_target_grid",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_لابيل_فيولينس": "pepq.eda.pep_eda.PepEDA.plot_label_violins",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_وفيرفيو": "pepq.eda.pep_eda.PepEDA.plot_overview",
    "بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ينريتشمينت": "pepq.eda.pep_eda.PepEDA.plot_enrichment",
    "بيبق_يدا_يمبورتانك_ترين_افتراضي_رف_يمبورتانك": "pepq.eda.importance.train_default_rf_importance",
    "بيبق_يو_حمّل_جسون": "pepq.io.load_json",
    "بيبق_يو_ساف_جسون": "pepq.io.save_json",
}

PEPQ_CONSTS = {
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_NEG": "pepq.metrics.plot_classification.COLOR_NEG",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_POS": "pepq.metrics.plot_classification.COLOR_POS",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_PR": "pepq.metrics.plot_classification.COLOR_PR",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_ROC": "pepq.metrics.plot_classification.COLOR_ROC",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_باسيلين": "pepq.metrics.plot_classification.COLOR_BASELINE",
    "بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_اكسينت": "pepq.metrics.plot_classification.ACCENT",
}

IMPORT_MODULES = ['pepq', 'pepq.calibration.ad_conformal', 'pepq.data.build_data', 'pepq.data.config', 'pepq.data.display', 'pepq.data.feature_importance', 'pepq.data.preprocessor', 'pepq.data.steps', 'pepq.eda.base', 'pepq.eda.importance', 'pepq.eda.pep_eda', 'pepq.io', 'pepq.metrics.metrics', 'pepq.metrics.plot_classification', 'pepq.metrics.plot_regression', 'pepq.model.classification', 'pepq.model.feature_engineer', 'pepq.model.helpers', 'pepq.model.multi_model', 'pepq.model.regression', 'pepq.pepq']
IMPORT_CHECK = r"(?<![\w.])(?:pepq)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PEPQ_HELP = [
    "# pepq - مكتبة pepq للغة APL",
]

_PEPQ_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pepq_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PEPQ_CONSTS:
        return PEPQ_CONSTS[word]
    if word in PEPQ_FUNCS:
        return PEPQ_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PEPQ_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PEPQ_TOKEN.sub(_pepq_replace, text)
