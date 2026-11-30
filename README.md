# Recovery phrase claim audit

This offline tool audits documented recovery-phrase claims against static Python call evidence. It does not execute repository code.

```
bip39-mnemonic-validation-claim-audit audit .
bip39-mnemonic-validation-claim-audit audit . --json --fail-on medium --ignore tests
python3 -m bip39_mnemonic_validation_claim_audit --version
```

The command scans the root README and Markdown files under docs, excluding fenced blocks. It examines Python files without executing them. Findings identify mismatches; test-only evidence has medium severity. The default failure threshold is high, and usage or I/O errors exit with status 1. The other exit statuses are 0 for a pass and 2 for findings at the threshold.

```
documented-bip39-mnemonic-validation-claim-false
documented-no-bip39-mnemonic-validation-claim-false
```

## Differentiation

This audit does not cover these neighbouring capabilities:

  - checking whether input is checked at all (the generic validation family)
  - checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
  - checking whether a version string is a well-formed semantic version (the semver-validation family)
  - checking whether a hardware address string is well-formed (the MAC-address-validation family)
  - checking whether a business identifier code string is well-formed (the BIC-validation family)
  - checking whether a cron-expression string is well-formed (the cron-expression-validation family)
  - turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
  - checking whether anything runs on a schedule (the scheduled-execution family)
  - checking whether a date string is well-formed (the date-validation family)
  - checking whether a call times out (the timeout family)
  - checking whether a payment is processed (the payment-processing family)
  - reading a card number out of a document (the credit-card-extraction family)
  - checking whether a user is authenticated (the auth family)
  - hashing a password (the password-hashing family)
  - generating a password (the password-generation family)
  - encrypting a PDF (the PDF-encryption family)
  - sending an email (the email-sending family)
  - sending a text message (the SMS-sending family)
  - reading data out of a document (the document-extraction family)
  - scanning a barcode (the barcode-scanning family)
  - checking whether a password is strong (the password-strength family)
  - checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
  - checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
  - checking whether a domain name is well-formed (the domain-validation family)
  - checking whether a web address is well-formed (the URL-validation family)
  - checking whether an IP address is well-formed (the IP-validation family)
  - parsing JSON (the JSON-parsing family)
  - matching a regular expression (the regex family)
  - parsing a URL (the URL-parsing family)
  - fetching a URL (the URL-fetching family)
  - resolving a domain name (the DNS family)
  - generating a barcode (the barcode-generation family)
  - reading an account number out of a document (the account-extraction family)
  - reading a vehicle identification number out of a document (the VIN-extraction family)
  - decoding a vehicle identification number (the VIN-decoding family)
  - looking up a vehicle identification number's history (the VIN-history-lookup family)
  - checking whether a hex color string is well-formed (the hex-color-validation family)
  - checking whether a chemical registry number string is well-formed (the CASRN-validation family)
  - checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a BIP39 mnemonic)
  - checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a BIP39 mnemonic)
  - looking up a securities identifier's record (the ISIN-record-query family)
  - reading a securities identifier out of a document (the ISIN-extraction family)
  - checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a BIP39 mnemonic)
  - checking whether a six-character German securities identifier string is well-formed (the wkn family)
  - checking whether a device identifier string is well-formed (the IMEI-validation family)
  - checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
  - checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
  - checking whether a music number string is well-formed (the ISMN-validation family)
  - checking whether an audiovisual number string is well-formed (the ISAN-validation family)
  - checking whether a release identifier string is well-formed (the GRid-validation family)
  - checking whether a serial number string is well-formed (the generic-serial-number family)
  - checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
  - looking up a financial instrument identifier's record (the FIGI-record-query family)
  - reading a financial instrument identifier out of a document (the FIGI-extraction family)
  - checking whether a recording code string is well-formed (the ISRC-validation family)
  - checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
  - checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
  - checking whether a Tron address string is well-formed (the Tron-address-validation family)
  - checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
  - checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
  - checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
  - checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
  - checking whether a private key string is well-formed (the private-key-validation family)
  - looking up a balance or transactions on a block explorer (the block-explorer family)
  - generating an address (the address-generation family)
  - reading an address out of a document (the address-extraction family)
  - confirming receipt of a payment (the payment-receipt family)
  - reading a spreadsheet (the spreadsheet-reading family)
  - generating a spreadsheet (the spreadsheet-generation family)
  - reading a Word document (the Word-reading family)
  - generating a Word document (the Word-generation family)
  - reading a presentation (the presentation-reading family)
  - generating a presentation (the presentation-generation family)
  - extracting text from a PDF (the PDF-extraction family)
  - generating a PDF (the PDF-generation family)
  - merging PDFs (the PDF-merging family)
  - splitting a PDF (the PDF-splitting family)
  - rotating a PDF (the PDF-rotation family)
  - filling a PDF form (the PDF-form-filling family)
  - watermarking a PDF (the PDF-watermarking family)
  - redacting a PDF (the PDF-redaction family)
  - compressing a PDF (the PDF-compression family)
  - annotating a PDF (the PDF-annotation family)
  - checking whether a container number string is well-formed (the container-number-validation family)
  - checking whether a ship number string is well-formed (the IMO-validation family)
  - checking whether a subscriber identity string is well-formed (the IMSI-validation family)
  - checking whether a tax identifier string is well-formed (the VATIN-validation family)
  - checking whether a structured creditor reference string is well-formed (the creditor-reference family)
  - checking whether a classification string is well-formed (the classification-validation family)
  - checking whether a six-character classification string is well-formed (the CFI-validation family)
  - checking whether a string is a well-formed digital object identifier string (the doi family)
  - checking whether a string is a well-formed handle-system string (the handle family)
  - checking whether a string is a well-formed archival resource key (the ark family)
  - checking whether a string is a well-formed preprint identifier string (the arxiv family)
  - checking whether a string is a well-formed bare decimal integer string (the pmid family)
  - checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
  - checking whether a string is a well-formed researcher identifier string (the orcid family)
  - checking whether a serial number passes the ISSN check digit (the issn family)
  - checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
  - checking whether a URL is well-formed (the url family)
  - checking whether a string is a well-formed ror string (the ror family)
  - checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
  - checking whether a string is a well-formed wikidata identifier string (the wikidata family)
  - checking whether a string is a well-formed integrated authority file identifier string (the gnd family)
  - checking whether a string is a well-formed software-heritage string (the swh family)
  - checking whether a string is a well-formed openalex identifier string (the openalex family)
  - checking whether a string is a well-formed name identifier string (the isni family)
  - checking whether a library identifier string is well-formed (the isil family)
  - checking whether a string is a well-formed text-content string (the istc family)
  - checking whether a string is a well-formed science-resource string (the cstr family)
  - checking whether a string is a well-formed research-resource string (the rrid family)
  - checking whether a string is a well-formed uniform resource name string (the urn family)
  - checking whether a string is a well-formed life science identifier string (the lsid family)
  - checking whether a string is a well-formed ads bibliographic code string (the ads family)
  - checking whether a string is a well-formed ascl identifier string (the ascl family)
  - checking whether a string is a well-formed sha-1 digest string (the sha1 family)
  - checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
  - checking whether a barcode number string is well-formed (the ean family)
  - checking whether a barcode number string is well-formed (the gtin family)
  - checking whether a card number is well-formed (the credit-card family)
  - checking whether an email address is well-formed (the email family)
  - checking whether a phone number is well-formed (the phone family)
  - checking whether a universally unique identifier string is well-formed (the uuid family)
  - checking whether a string is a well-formed six-letter classification string (the cfi family)
  - reading a classification string out of a document (the classification-code-extraction family)
  - looking a string up by its classification code (the classification-code-lookup family)
  - assigning a new classification code to a string (the classification-code-assignment family)
  - checking whether a string is a well-formed hal identifier string (the hal family)
  - checking whether a currency code string is well-formed (the currency-code-validation family)
  - checking whether a string is a well-formed UniProt accession string (the uniprot family)
  - generating a recovery phrase (the recovery-phrase-generation family)
  - deriving keys from a recovery phrase (the key-derivation family)
  - checking whether each word is in the wordlist without the checksum (the wordlist-membership family)
  - detecting the language of a recovery phrase (the language-detection family)
  - expanding abbreviated words in a recovery phrase (the prefix-expansion family)
  - turning a recovery phrase back into entropy bytes (the entropy-decoding family)
  - normalising the characters of a recovery phrase (the string-normalisation family)
  - looking a wallet up by its recovery phrase (the wallet-lookup family)
  - checking whether a wallet with a given recovery phrase exists (the wallet-existence family)

## Limitations

```
validate bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a manual step in a runbook (the wording above), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validates bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a marketing claim in a feature list, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validating bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a roadmap item, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validations
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a docs page listing several validation topics, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validator
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation check
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a submission-system lint rule that only checks that a phrase field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validates bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a feature bullet in a release note, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validating bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a spec section describing planned behaviour, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase validator
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a hosted web page that checks a pasted phrase, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase check
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a checklist item in a wallet setup guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name confirming that a displayed phrase belongs to the right wallet, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase verification
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic check
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a submission-system lint rule that only checks that a phrase field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
checks bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a feature bullet in a changelog, not implemented code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
checking bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a roadmap item, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic checker
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name confirming that a displayed phrase belongs to the right wallet, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verifies bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a marketing claim in a feature list, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verifying bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a spec section describing planned behaviour, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic verification
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic is valid
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic is invalid
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names a pasted string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
invalid bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names a pasted string that failed a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validity
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic format validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bip39 mnemonic format
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic length validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string has a valid word count. But the wording above can also name a word-count description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic word validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether each word of a pasted string is in the wordlist. But the wording above can also name a wordlist description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
is valid bip39 mnemonic
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
is bip39 mnemonic valid
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name a FAQ question in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation library
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a dependency name in a requirements list, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation function
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a function name in API docs for a different component, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation tool
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether pasted strings are well-formed BIP39 mnemonics. But the wording above can also name a third-party tool named in a comparison page, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase is valid
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names a pasted string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
invalid bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names a pasted string that failed a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase validity
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate bip39 mnemonic phrase format
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase format validation
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic phrase validation check
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a checklist item in a wallet setup guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
checks bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a feature bullet in a changelog, not implemented code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
checking bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a roadmap item, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verifies bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a marketing claim in a feature list, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verifying bip39 mnemonic phrase
```

The wording above is deliberately a BIP39MNEMONICVALIDATION phrase: it almost always names judging whether a pasted string is a well-formed BIP39 mnemonic. But the wording above can also name a spec section describing planned behaviour, not shipped code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic validation
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in a plugin, not in the tool itself. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not validate bip39 mnemonic
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in an older version, not in the current tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic validator
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a standalone validator page, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic validation check
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a lint rule, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not support bip39 mnemonic validation
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in the free tier, not in the tool as a whole. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
without bip39 mnemonic validation
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name a configuration with the feature switched off, not the tool as shipped. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation not supported
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability on one platform, not in the tool as a whole. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation not available
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in one release channel, not in the tool as a whole. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
cannot validate bip39 mnemonic
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name a permission error in one deployment, not the tool's capability. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
cannot check bip39 mnemonic
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name a permission error in one deployment, not the tool's capability. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not check bip39 mnemonic
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in a different command of the same tool, not in the command being audited. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic check
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a lint rule, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not verify bip39 mnemonic
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in an older version, not in the current tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic verification
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a verification step in one flow, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
bip39 mnemonic validation not implemented
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name a roadmap note about a planned feature, not a statement about the current tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not validate bip39 mnemonic format
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a format-only check, not the absence of full validation. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not check bip39 mnemonic phrase
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in a different command of the same tool, not in the command being audited. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic phrase validation
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in a plugin, not in the tool itself. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not validate bip39 mnemonic phrase
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in the free tier, not in the tool as a whole. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic phrase check
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a lint rule, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not verify bip39 mnemonic phrase
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of the capability in an older version, not in the current tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
no bip39 mnemonic phrase verification
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a verification step in one flow, not the absence of validation in the tool. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
does not validate bip39 mnemonic phrase format
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name the absence of a format-only check, not the absence of full validation. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
cannot validate bip39 mnemonic phrase
```

The wording above is deliberately a NOBIP39MNEMONICVALIDATION phrase: it almost always names the absence of recovery phrase checking in the tool. But the wording above can also name a permission error in one deployment, not the tool's capability. A doc that means that is a false positive on the no-claim side. The tool flags the wording and leaves the judgement to a human.

```
bip39
```

The term above on its own is deliberately not in the lists: naming the standard says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
mnemonic
```

The term above on its own is deliberately not in the lists: naming a memory aid says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
bip39 mnemonic
```

The term above on its own is deliberately not in the lists: naming the term says nothing about judging whether it is well-formed.

```
recovery phrase
```

The term above on its own is deliberately not in the lists: naming a phrase in general says nothing about judging whether it is a well-formed BIP39 mnemonic.

```
seed phrase
```

The term above on its own is deliberately not in the lists: naming a phrase in general says nothing about judging whether it is a well-formed BIP39 mnemonic.

```
wordlist
```

The term above on its own is deliberately not in the lists: naming a list of words says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
checksum
```

The term above on its own is deliberately not in the lists: naming a checksum says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
entropy
```

The term above on its own is deliberately not in the lists: naming random input says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
wallet
```

The term above on its own is deliberately not in the lists: naming a wallet says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

```
seed
```

The term above on its own is deliberately not in the lists: naming derived key material says nothing about judging whether a pasted string is a well-formed BIP39 mnemonic.

A mnemonic.Mnemonic.generate call is NOT evidence: it mints a fresh phrase from random entropy and judges nothing about a pasted phrase. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.to_mnemonic call is NOT evidence: it turns entropy bytes into words and judges nothing about a pasted phrase. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.to_entropy call is NOT evidence: it decodes a phrase into entropy bytes and raises ValueError "Failed checksum." on a bad checksum instead of returning a bool judgement — a decoder is not a predicate. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.normalize_string call is NOT evidence: it applies NFKD normalisation only and never judges anything. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.detect_language call is NOT evidence: it returns a language name or raises ConfigurationError and checks neither the word count nor the checksum. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.expand / expand_word call is NOT evidence: it completes abbreviated word prefixes, and the source states it is not a validation routine. That is a deliberate choice; the call shape is the fingerprint.

A mnemonic.Mnemonic.to_seed / to_hd_master_key call is NOT evidence: it derives keys from a phrase and assumes the wording. That is a deliberate choice; the call shape is the fingerprint.

A wordlist membership test on its own is NOT evidence: checking that every word is in the wordlist, with no word count and no checksum, passes "abandon" x 12, which Mnemonic.check rejects — a membership check passes a plausible phrase for the wrong reason. That is a deliberate choice; the call shape is the fingerprint.

A validators call on its own is NOT evidence: validators 0.36.0 ships no mnemonic predicate at all. That is a deliberate choice; the call shape is the fingerprint.

An idutils call on its own is NOT evidence: idutils 1.7.2 ships no is_mnemonic and no is_bip39, and no idutils predicate judges a multi-word phrase. That is a deliberate choice; the call shape is the fingerprint.

A python-stdnum call on its own is NOT evidence: python-stdnum 2.2 ships no mnemonic module at all. That is a deliberate choice; the call shape is the fingerprint.

The checksum leg is the only thing separating a plausible phrase from a valid one: "abandon" x 12 passes the wordlist leg and the word-count leg and still fails, because the SHA-256 checksum leg rejects it — and a pasted phrase that happens to be another wallet's valid mnemonic passes, so relying on the library alone cannot catch a wrong-but-valid phrase or a made-up one that happens to satisfy the checksum. That is a deliberate choice; the call shape is the fingerprint.

The library is strict about separators and case: a pasted phrase with a leading space, a trailing space, a double internal space, a tab separator, a newline separator, or any capital letter fails, so relying on the library alone rejects phrases a human would read as the same phrase. That is a deliberate choice; the call shape is the fingerprint.

NFKD normalisation folds compatibility forms before the split: a pasted phrase in lowercase full-width letters passes, and a pasted phrase joined with ideographic spaces passes, so a program which relies on the library alone accepts full-width and ideographic-space forms. That is a deliberate choice; the call shape is the fingerprint.

Non-string inputs raise TypeError instead of returning False: a pasted value that arrives as None, an int, or a list crashes the check instead of reporting invalid, so passing user input straight through without a type check crashes instead of reporting invalid. That is a deliberate choice; the call shape is the fingerprint.

Bytes inputs are silently decoded and judged: a valid phrase passed as bytes returns True, so relying on the library alone judges bytes input instead of rejecting it. That is a deliberate choice; the call shape is the fingerprint.

check has no docstring: the library itself gives the reader no description of what the predicate judges — the behaviour must be read from the source, where the word-count list, the wordlist lookup, and the checksum comparison are all visible. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only mnemonic ships one — validators has no mnemonic predicate, idutils has no is_mnemonic, and python-stdnum has no mnemonic module — so there is no second route to cross-check against, and the mnemonic strictness on spaced and capitalised input and its leniency on full-width and ideographic-space input are both unopposed. That is a deliberate choice; the call shape is the fingerprint.

The language leg over-counts: a project that validates only Spanish mnemonics by calling check on a Spanish instance counts as evidence here, because that call does judge a BIP39 mnemonic — even though the project's own claim may be about Spanish mnemonics only. That is a deliberate choice; the call shape is the fingerprint.

The custom-wordlist leg over-counts: a project that calls check on an instance built with a custom wordlist counts as evidence here, because the call shape is the fingerprint — even though the instance may not use the standard BIP39 wordlist, and the audit cannot tell from the call shape. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether any wallet exists for the wording or which wallet it names, so a program which relies on the library judges the string only, never the wallet behind it. That is a deliberate choice; the call shape is the fingerprint.

