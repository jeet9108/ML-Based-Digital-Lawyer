import unittest

from legal_nlp.classifier import LegalQueryClassifier
from legal_nlp.preprocessor import preprocess_text


class TestLegalQueryClassifier(unittest.TestCase):
    def test_preprocessing_strips_stopwords_and_builds_bigrams(self):
        tokens = preprocess_text("The landlord is refusing my security deposit!")
        self.assertIn("landlord", tokens)
        self.assertIn("security", tokens)
        self.assertNotIn("the", tokens)
        self.assertTrue(any("_" in tok for tok in tokens))

    def test_classifier_routes_queries_accurately(self):
        clf = LegalQueryClassifier().fit()
        cases = [
            ("Landlord refuses to refund security deposit", "Tenancy & Property"),
            ("Someone hacked my account and stole UPI money via OTP", "Cyber Law & IT Act"),
            ("Employer did not pay my two months salary", "Employment & Labour"),
            ("Online store sent defective product and refused refund", "Consumer Protection"),
        ]
        for query, expected in cases:
            result = clf.analyze(query)
            self.assertEqual(result["predicted_category"], expected)
            self.assertGreater(result["confidence"], 0.3)

    def test_stratified_evaluation_accuracy(self):
        metrics = LegalQueryClassifier.evaluate_stratified_split()
        self.assertGreaterEqual(metrics["accuracy"], 0.8)
        self.assertGreaterEqual(metrics["macro_f1"], 0.75)


if __name__ == "__main__":
    unittest.main()
