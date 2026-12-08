# مكتبة pepq للغة APL

مكتبة pepq للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pepq`.

## التثبيت

```
عمار مكتبة تحميل pepq
```

أو من داخل مشروعك:

```apl
استورد pepq
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pepq`، فلازم تكون متسطبة:

```
pip install pepq
```

## الكلمات اللي بتضيفها

**160 عنصراً عربياً** (الدوال: 154، الثوابت: 6).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد` | `pepq.data.config.PreprocessorConfig` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_إلى_قاموس` | `pepq.data.config.PreprocessorConfig.to_dict` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_بويلد_ستيبس` | `pepq.data.config.PreprocessorConfig.build_steps` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_ديدوب` | `pepq.data.config.PreprocessorConfig.set_dedup` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_ريتورن_داتافرام` | `pepq.data.config.PreprocessorConfig.set_return_dataframe` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_سكالير` | `pepq.data.config.PreprocessorConfig.set_scaler` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_ضبط_فاريانك` | `pepq.data.config.PreprocessorConfig.set_variance` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_فاليدات` | `pepq.data.config.PreprocessorConfig.validate` | دالة |
| `بيبق_بيانات_إعداد_بريبروسيسور_إعداد_فروم_قاموس` | `pepq.data.config.PreprocessorConfig.from_dict` | دالة |
| `بيبق_بيانات_إعداد_ديدوب_إعداد` | `pepq.data.config.DedupConfig` | دالة |
| `بيبق_بيانات_إعداد_ديدوب_إعداد_إلى_قاموس` | `pepq.data.config.DedupConfig.to_dict` | دالة |
| `بيبق_بيانات_إعداد_ديدوب_إعداد_ضبط_احذف_روس` | `pepq.data.config.DedupConfig.set_remove_rows` | دالة |
| `بيبق_بيانات_إعداد_ديدوب_إعداد_ضبط_احذف_كولومنس` | `pepq.data.config.DedupConfig.set_remove_columns` | دالة |
| `بيبق_بيانات_إعداد_سكالير_إعداد` | `pepq.data.config.ScalerConfig` | دالة |
| `بيبق_بيانات_إعداد_سكالير_إعداد_إلى_قاموس` | `pepq.data.config.ScalerConfig.to_dict` | دالة |
| `بيبق_بيانات_إعداد_سكالير_إعداد_ضبط_سكالير` | `pepq.data.config.ScalerConfig.set_scaler` | دالة |
| `بيبق_بيانات_إعداد_فاريانك_إعداد` | `pepq.data.config.VarianceConfig` | دالة |
| `بيبق_بيانات_إعداد_فاريانك_إعداد_إلى_قاموس` | `pepq.data.config.VarianceConfig.to_dict` | دالة |
| `بيبق_بيانات_إعداد_فاريانك_إعداد_ضبط_ثريشولد` | `pepq.data.config.VarianceConfig.set_threshold` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور` | `pepq.data.preprocessor.DataPreprocessor` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ترانسفورم` | `pepq.data.preprocessor.DataPreprocessor.transform` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ترانسفورم_دف` | `pepq.data.preprocessor.DataPreprocessor.transform_df` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_جلب_فيتور_ناميس_اوت` | `pepq.data.preprocessor.DataPreprocessor.get_feature_names_out` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_سوماري` | `pepq.data.preprocessor.DataPreprocessor.summary` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_ضبط_إعداد` | `pepq.data.preprocessor.DataPreprocessor.set_config` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فروم_إعداد` | `pepq.data.preprocessor.DataPreprocessor.from_config` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت` | `pepq.data.preprocessor.DataPreprocessor.fit` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت_بريديكت` | `pepq.data.preprocessor.DataPreprocessor.fit_predict` | دالة |
| `بيبق_بيانات_بريبروسيسور_بيانات_بريبروسيسور_فيت_ترانسفورم` | `pepq.data.preprocessor.DataPreprocessor.fit_transform` | دالة |
| `بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين` | `pepq.data.display.NiceDisplayMixin` | دالة |
| `بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين_إلى_قاموس` | `pepq.data.display.NiceDisplayMixin.to_dict` | دالة |
| `بيبق_بيانات_ديسبلي_نيك_ديسبلي_ميكسين_هيلب` | `pepq.data.display.NiceDisplayMixin.help` | دالة |
| `بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب` | `pepq.data.steps.RemoveDuplicatesStep` | دالة |
| `بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_ترانسفورم` | `pepq.data.steps.RemoveDuplicatesStep.transform` | دالة |
| `بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_فيت` | `pepq.data.steps.RemoveDuplicatesStep.fit` | دالة |
| `بيبق_بيانات_ستيبس_احذف_دوبليكاتيس_ستيب_فيت_ترانسفورم` | `pepq.data.steps.RemoveDuplicatesStep.fit_transform` | دالة |
| `بيبق_بيانات_ستيبس_سكالير_ستيب` | `pepq.data.steps.ScalerStep` | دالة |
| `بيبق_بيانات_ستيبس_سكالير_ستيب_ترانسفورم` | `pepq.data.steps.ScalerStep.transform` | دالة |
| `بيبق_بيانات_ستيبس_سكالير_ستيب_فيت` | `pepq.data.steps.ScalerStep.fit` | دالة |
| `بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب` | `pepq.data.steps.VarianceFilterStep` | دالة |
| `بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب_ترانسفورم` | `pepq.data.steps.VarianceFilterStep.transform` | دالة |
| `بيبق_بيانات_ستيبس_فاريانك_صفّي_ستيب_فيت` | `pepq.data.steps.VarianceFilterStep.fit` | دالة |
| `بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت` | `pepq.data.feature_importance.FeatureImportanceReport` | دالة |
| `بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_بلوت_كل` | `pepq.data.feature_importance.FeatureImportanceReport.plot_all` | دالة |
| `بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_بلوت_يمبورتانك` | `pepq.data.feature_importance.FeatureImportanceReport.plot_importance` | دالة |
| `بيبق_بيانات_فيتور_يمبورتانك_فيتور_يمبورتانك_ريبورت_فيت` | `pepq.data.feature_importance.FeatureImportanceReport.fit` | دالة |
| `بيبق_بيبق_بيب_Q` | `pepq.pepq.PepQ` | دالة |
| `بيبق_بيبق_بيب_Q_ارتيفاكتس` | `pepq.pepq.PepQArtifacts` | دالة |
| `بيبق_بيبق_بيب_Q_بريديكت` | `pepq.pepq.PepQ.predict` | دالة |
| `بيبق_بيبق_بيب_Q_بريديكت_كونفيدينت` | `pepq.pepq.PepQ.predict_confident` | دالة |
| `بيبق_بيبق_بيب_Q_بويلد_ادكونفورمال` | `pepq.pepq.PepQ.build_adconformal` | دالة |
| `بيبق_بيبق_بيب_Q_بويلد_بريبروسيسور` | `pepq.pepq.PepQ.build_preprocessor` | دالة |
| `بيبق_بيبق_بيب_Q_بويلد_داتافرام` | `pepq.pepq.PepQ.build_dataframe` | دالة |
| `بيبق_بيبق_بيب_Q_بويلد_موديل` | `pepq.pepq.PepQ.build_model` | دالة |
| `بيبق_بيبق_بيب_Q_بيك_وبيراتينج_بوينت` | `pepq.pepq.PepQ.pick_operating_point` | دالة |
| `بيبق_بيبق_بيب_Q_ترانسفورم` | `pepq.pepq.PepQ.transform` | دالة |
| `بيبق_بيبق_بيب_Q_جلب_X` | `pepq.pepq.PepQ.get_X` | دالة |
| `بيبق_بيبق_بيب_Q_جلب_كسي` | `pepq.pepq.PepQ.get_xy` | دالة |
| `بيبق_بيبق_بيب_Q_حمّل` | `pepq.pepq.PepQ.load` | دالة |
| `بيبق_بيبق_بيب_Q_ساف` | `pepq.pepq.PepQ.save` | دالة |
| `بيبق_بيبق_بيب_Q_سكان_ويدث_تراديوف` | `pepq.pepq.PepQ.scan_width_tradeoff` | دالة |
| `بيبق_بيبق_بيب_Q_ضبط_افتراضي_ثريشولد` | `pepq.pepq.PepQ.set_default_threshold` | دالة |
| `بيبق_بيبق_بيب_Q_فيت` | `pepq.pepq.PepQ.fit` | دالة |
| `بيبق_بيبق_بيب_Q_كاليبرات_ثريشولد` | `pepq.pepq.PepQ.calibrate_threshold` | دالة |
| `بيبق_بيبق_بيب_Q_كومباكت` | `pepq.pepq.PepQ.compact` | دالة |
| `بيبق_بيبق_بيب_Q_ماك_افتراضي_بريبروسيسور_كفج` | `pepq.pepq.PepQ.make_default_preprocessor_cfg` | دالة |
| `بيبق_بيبق_بيب_Q_نورماليز_تراديوف_دف` | `pepq.pepq.PepQ.normalize_tradeoff_df` | دالة |
| `بيبق_بيبق_بيب_Q_هيلب` | `pepq.pepq.PepQ.help` | دالة |
| `بيبق_بيبق_بيب_Q_ينسور_تراديوف` | `pepq.pepq.PepQ.ensure_tradeoff` | دالة |
| `بيبق_بيبق_بيك_ثريشولد` | `pepq.pepq.pick_threshold` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير` | `pepq.pepq.TradeoffCoercer` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير_فروم_اتر` | `pepq.pepq.TradeoffCoercer.from_attr` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير_فروم_تسلسل` | `pepq.pepq.TradeoffCoercer.from_sequence` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير_فروم_مابينج` | `pepq.pepq.TradeoffCoercer.from_mapping` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير_فروم_نومبي` | `pepq.pepq.TradeoffCoercer.from_numpy` | دالة |
| `بيبق_بيبق_تراديوف_كويرسير_كويرك` | `pepq.pepq.TradeoffCoercer.coerce` | دالة |
| `بيبق_بيبق_تراديوف_نورماليزير` | `pepq.pepq.TradeoffNormalizer` | دالة |
| `بيبق_بيبق_تراديوف_نورماليزير_نورماليز` | `pepq.pepq.TradeoffNormalizer.normalize` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال` | `pepq.calibration.ad_conformal.ADConformal` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_بريديكت` | `pepq.calibration.ad_conformal.ADConformal.predict` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_بريديكت_كونفيدينت_ويث_ثريشولد` | `pepq.calibration.ad_conformal.ADConformal.predict_confident_with_threshold` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_سكان_ويدث_تراديوف` | `pepq.calibration.ad_conformal.ADConformal.scan_width_tradeoff` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_فيت` | `pepq.calibration.ad_conformal.ADConformal.fit` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_ويدث_سكور` | `pepq.calibration.ad_conformal.ADConformal.width_score` | دالة |
| `بيبق_كاليبراتيون_اد_كونفورمال_AD_كونفورمال_ين_دومين` | `pepq.calibration.ad_conformal.ADConformal.in_domain` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور` | `pepq.model.regression.DockQRegressor` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_بريديكت` | `pepq.model.regression.DockQRegressor.predict` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_بريديكت_ويث_ينتيرفال` | `pepq.model.regression.DockQRegressor.predict_with_interval` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_ضبط_سكور_ريكويست` | `pepq.model.regression.DockQRegressor.set_score_request` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_ضبط_فيت_ريكويست` | `pepq.model.regression.DockQRegressor.set_fit_request` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_فيت` | `pepq.model.regression.DockQRegressor.fit` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_فيت_بريديكت` | `pepq.model.regression.DockQRegressor.fit_predict` | دالة |
| `بيبق_موديل_ريجريسيون_دوك_Q_ريجريسور_يفالوات` | `pepq.model.regression.DockQRegressor.evaluate` | دالة |
| `بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير` | `pepq.model.feature_engineer.FeatureEngineer` | دالة |
| `بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_ترانسفورم` | `pepq.model.feature_engineer.FeatureEngineer.transform` | دالة |
| `بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_فيت` | `pepq.model.feature_engineer.FeatureEngineer.fit` | دالة |
| `بيبق_موديل_فيتور_ينجينير_فيتور_ينجينير_فيت_ترانسفورم` | `pepq.model.feature_engineer.FeatureEngineer.fit_transform` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير` | `pepq.model.classification.DockQClassifier` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت` | `pepq.model.classification.DockQClassifier.predict` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت_بروبا` | `pepq.model.classification.DockQClassifier.predict_proba` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_بريديكت_ويث_كونفيدينك` | `pepq.model.classification.DockQClassifier.predict_with_confidence` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_ضبط_سكور_ريكويست` | `pepq.model.classification.DockQClassifier.set_score_request` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_ضبط_فيت_ريكويست` | `pepq.model.classification.DockQClassifier.set_fit_request` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_فيت` | `pepq.model.classification.DockQClassifier.fit` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_فيت_بريديكت` | `pepq.model.classification.DockQClassifier.fit_predict` | دالة |
| `بيبق_موديل_كلاسيفيكاتيون_دوك_Q_كلاسيفير_يفالوات_سيليكتيف` | `pepq.model.classification.DockQClassifier.evaluate_selective` | دالة |
| `بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور` | `pepq.model.multi_model.MultiModelRepeatedRegressor` | دالة |
| `بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_راو_بريديكتيونس_دف` | `pepq.model.multi_model.MultiModelRepeatedRegressor.raw_predictions_df` | دالة |
| `بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_ساف_راو_بريديكتيونس_كسف` | `pepq.model.multi_model.MultiModelRepeatedRegressor.save_raw_predictions_csv` | دالة |
| `بيبق_موديل_مولتي_موديل_مولتي_موديل_ريبيتيد_ريجريسور_فيت` | `pepq.model.multi_model.MultiModelRepeatedRegressor.fit` | دالة |
| `بيبق_موديل_هيلبيرس_يملك_مابي_ريجريسيون` | `pepq.model.helpers.has_mapie_regression` | دالة |
| `بيبق_موديل_هيلبيرس_يملك_مابي_كلاسيفيكاتيون` | `pepq.model.helpers.has_mapie_classification` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_بلوت_ريجريسيون_ريبورت` | `pepq.metrics.plot_regression.plot_regression_report` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت` | `pepq.metrics.plot_regression.RegressionReport` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_بلوت` | `pepq.metrics.plot_regression.RegressionReport.plot` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_ضبط_ين_دومين` | `pepq.metrics.plot_regression.RegressionReport.set_in_domain` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_فروم_اريس` | `pepq.metrics.plot_regression.RegressionReport.from_arrays` | دالة |
| `بيبق_ميتريكس_بلوت_ريجريسيون_ريجريسيون_ريبورت_فروم_داتافرام` | `pepq.metrics.plot_regression.RegressionReport.from_dataframe` | دالة |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_بلوت_كلاسيفيكاتيون_ريبورت` | `pepq.metrics.plot_classification.plot_classification_report` | دالة |
| `بيبق_ميتريكس_ميتريكس_إلى_جسون_سيرياليزابل` | `pepq.metrics.metrics.to_json_serializable` | دالة |
| `بيبق_ميتريكس_ميتريكس_ريجريسيون_ريبورت_دف` | `pepq.metrics.metrics.regression_report_df` | دالة |
| `بيبق_ميتريكس_ميتريكس_ريجريسيون_ريبورت_قاموس` | `pepq.metrics.metrics.regression_report_dict` | دالة |
| `بيبق_ميتريكس_ميتريكس_ريجريسيون_كف_سوماري` | `pepq.metrics.metrics.regression_cv_summary` | دالة |
| `بيبق_ميتريكس_ميتريكس_فرّغ_ريبورت_إلى_جسون` | `pepq.metrics.metrics.dump_report_to_json` | دالة |
| `بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_ريبورت_دف` | `pepq.metrics.metrics.classification_report_df` | دالة |
| `بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_ريبورت_قاموس` | `pepq.metrics.metrics.classification_report_dict` | دالة |
| `بيبق_ميتريكس_ميتريكس_كلاسيفيكاتيون_كف_سوماري` | `pepq.metrics.metrics.classification_cv_summary` | دالة |
| `بيبق_ميتريكس_ميتريكس_ميتريكس_كالكولاتور` | `pepq.metrics.metrics.MetricsCalculator` | دالة |
| `بيبق_ميتريكس_ميتريكس_ميتريكس_كالكولاتور_فيت` | `pepq.metrics.metrics.MetricsCalculator.fit` | دالة |
| `بيبق_يدا_أساس_أساس_EDA` | `pepq.eda.base.BaseEDA` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_بكا` | `pepq.eda.base.BaseEDA.plot_pca` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_بيرويس` | `pepq.eda.base.BaseEDA.plot_pairwise` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_ديستريبوتيونس` | `pepq.eda.base.BaseEDA.plot_distributions` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_كور_كلوستيرماب` | `pepq.eda.base.BaseEDA.plot_corr_clustermap` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_كوريلاتيون_تريانجل` | `pepq.eda.base.BaseEDA.plot_correlation_triangle` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_بلوت_هيكسبين` | `pepq.eda.base.BaseEDA.plot_hexbin` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_ديتيكت_اوتليرس_يقر` | `pepq.eda.base.BaseEDA.detect_outliers_iqr` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_ضبط_فيتور_يمبورتانك` | `pepq.eda.base.BaseEDA.set_feature_importance` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_ضبط_فيتور_يمبورتانك_فروم_موديل` | `pepq.eda.base.BaseEDA.set_feature_importance_from_model` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_كومبوت_باسيك_إحصاءات` | `pepq.eda.base.BaseEDA.compute_basic_stats` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_كومبوت_جمّع_إحصاءات` | `pepq.eda.base.BaseEDA.compute_group_stats` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_كومبوت_كوريلاتيونس` | `pepq.eda.base.BaseEDA.compute_correlations` | دالة |
| `بيبق_يدا_أساس_أساس_EDA_كومبوت_ميسينج_سوماري` | `pepq.eda.base.BaseEDA.compute_missing_summary` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA` | `pepq.eda.pep_eda.PepEDA` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ثريشولد_ميتريكس` | `pepq.eda.pep_eda.PepEDA.plot_threshold_metrics` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_روك_بر` | `pepq.eda.pep_eda.PepEDA.plot_roc_pr` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ريسيدوالس` | `pepq.eda.pep_eda.PepEDA.plot_residuals` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_فيتور_تارجيت_جريد` | `pepq.eda.pep_eda.PepEDA.plot_feature_target_grid` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_لابيل_فيولينس` | `pepq.eda.pep_eda.PepEDA.plot_label_violins` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_وفيرفيو` | `pepq.eda.pep_eda.PepEDA.plot_overview` | دالة |
| `بيبق_يدا_بيب_يدا_بيب_EDA_بلوت_ينريتشمينت` | `pepq.eda.pep_eda.PepEDA.plot_enrichment` | دالة |
| `بيبق_يدا_يمبورتانك_ترين_افتراضي_رف_يمبورتانك` | `pepq.eda.importance.train_default_rf_importance` | دالة |
| `بيبق_يو_حمّل_جسون` | `pepq.io.load_json` | دالة |
| `بيبق_يو_ساف_جسون` | `pepq.io.save_json` | دالة |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_NEG` | `pepq.metrics.plot_classification.COLOR_NEG` | ثابت |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_POS` | `pepq.metrics.plot_classification.COLOR_POS` | ثابت |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_PR` | `pepq.metrics.plot_classification.COLOR_PR` | ثابت |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_ROC` | `pepq.metrics.plot_classification.COLOR_ROC` | ثابت |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_COLOR_باسيلين` | `pepq.metrics.plot_classification.COLOR_BASELINE` | ثابت |
| `بيبق_ميتريكس_بلوت_كلاسيفيكاتيون_اكسينت` | `pepq.metrics.plot_classification.ACCENT` | ثابت |
