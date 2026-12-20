# Requirement frontend attribution

Project source mapping and UD candidate rules are newly written here. No ARSENAL,
SVO extractor, SRL model, or third-party parser implementation is vendored.

* Stanza 1.11.0 — Stanford NLP; Apache-2.0. Its original LICENSE is alongside.
  https://github.com/stanfordnlp/stanza/tree/v1.11.0
* The bundled Stanza `utils/conll18_ud_eval.py` retains a Mozilla Public License
  2.0 header (UFAL, Charles University). The original notice is alongside.
  https://github.com/stanfordnlp/stanza/blob/v1.11.0/stanza/utils/conll18_ud_eval.py
  Full license: https://www.mozilla.org/en-US/MPL/2.0/
* Selected English model card: Apache-2.0, copied verbatim alongside; fixed
  revision 3485d1dd01841c4cace1834d8078395a6f5e4520 (v1.11.0).
* PyTorch 2.9.0+cpu — BSD-3-Clause and its bundled third-party notices, retained
  by the installed official wheel. Other locked distributions retain their own
  licenses; they are not collectively asserted to be MIT or Apache-2.0.

Models and library code are not included in the project source ZIP. The explicit
setup script downloads six fixed model files and checks SHA256; an upstream
English resources registry excerpt supplies metadata only. Runtime is local.
No training corpus is copied here. Model licensing is not corpus licensing.

Stanza 1.12+ is not selected: newer udtools/udapi dependencies have GPL licenses.
The 1.11 dependency list and real run with imports of both packages blocked were
checked during selection. Do not replace the pinned library without rechecking
model format, extraction quality and third-party notices.
