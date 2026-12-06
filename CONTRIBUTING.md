# Contributing | योगदान

## नेपाली

योगदान गर्नुभएकोमा धन्यवाद।

- नेपाली र अंग्रेजी पाठको अर्थ मिलाउनुहोस्।
- नयाँ पाठमा स्पष्ट सिकाइ उद्देश्य राख्नुहोस्।
- पाठ परिवर्तन गर्दा manifest को SHA-256 hash अपडेट गर्नुहोस्।
- उदाहरण र command परीक्षण गर्नुहोस्।
- अनुमति नभएको सामग्री नराख्नुहोस्।
- Password, API key वा निजी जानकारी commit नगर्नुहोस्।
- नयाँ सुविधा वा bug fix का लागि परीक्षण थप्नुहोस्।

## English

- Keep bilingual explanations technically consistent.
- Add clear learning objectives to new lessons.
- Update SHA-256 manifest hashes after lesson changes.
- Test examples and commands.
- Respect content licenses.
- Never commit credentials or private learner data.
- Include tests for bug fixes and new features.

## Local checks

    nol validate content
    python -m unittest discover -s tests -v
