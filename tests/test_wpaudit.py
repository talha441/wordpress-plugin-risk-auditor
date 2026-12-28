import unittest,sys,os
sys.path.insert(0,os.path.dirname(os.path.dirname(__file__)))
from wpaudit import analyze_files
class T(unittest.TestCase):
 def test_eval(self):self.assertGreaterEqual(analyze_files({'a.php':'<?php eval($_POST["x"]);'})['score'],18)
 def test_clean(self):self.assertEqual(analyze_files({'a.php':'<?php echo esc_html($x);'})['score'],0)
if __name__=='__main__':unittest.main()
