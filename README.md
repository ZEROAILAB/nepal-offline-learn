<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="320"/>

  <h1>Nepal Offline Learn</h1>
  <p><strong>Bilingual, offline-first learning tools maintained by ZERO AI Lab</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-Offline%20Learning-334155?style=for-the-badge" alt="Offline Learning"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepal-offline-learn">Repository</a></p>

</div>

---

<div align="center">

  <img src="https://raw.githubusercontent.com/ZEROAILAB/ZEROAILAB/main/zero-ai-lab.svg" alt="ZERO AI Lab" width="320"/>

  <h1>Nepal Offline Learn</h1>
  <p><strong>Bilingual, offline-first learning tools maintained by ZERO AI Lab.</strong></p>
  <p>
    <a href="https://github.com/ZEROAILAB"><img src="https://img.shields.io/badge/ZERO%20AI%20LAB-RESEARCH-0E7490?style=for-the-badge" alt="ZERO AI Lab"/></a>
    <img src="https://img.shields.io/badge/category-Offline%20Learning-334155?style=for-the-badge" alt="Offline Learning"/>
    <img src="https://img.shields.io/badge/status-early%20development-64748B?style=for-the-badge" alt="early development"/>
  </p>
  <p><a href="https://github.com/ZEROAILAB">Organization</a> · <a href="https://github.com/ZEROAILAB/nepal-offline-learn">Repository</a></p>

</div>

---

Bilingual, offline-first learning tools maintained by ZEROAILAB.

## नेपाली

इन्टरनेट उपलब्ध नभए पनि सिकाइ जारी राख्न सकियोस् भन्ने उद्देश्यले यो परियोजना बनाइएको हो।

यसमा नेपाली र अंग्रेजीका पाठ, स्थानीय खोज, SHA-256 सामग्री जाँच र स्थानीय सिकाइ प्रगति राख्ने सुविधा छन्।

यो स्वतन्त्र खुला स्रोत परियोजना हो, आधिकारिक शैक्षिक प्लेटफर्म होइन।

## English

A local bilingual lesson library with offline search, content integrity validation and private learning progress tracking.

## Features

- Nepali-English learning content
- Introductory lessons on Python, Git and Unicode
- SHA-256 lesson integrity checks
- English and Nepali text search
- Local-only learning progress
- Python command-line interface
- Automated tests

## Installation

    python -m pip install -e .

## Usage

    nol validate content
    nol search content "Python" --language en
    nol search content "नेपाली" --language ne
    nol progress content

## Tests

    python -m unittest discover -s tests -v

## Privacy

Search uses local files. Learning progress is stored locally and is not uploaded or synchronized.

SHA-256 detects changes against the manifest. It does not authenticate the publisher.

## Limitations

See [content and progress model](docs/content-and-progress-model.md) for lesson validation, search behavior, hashing, and local-storage boundaries.

This release is a Python command-line library, not a mobile or web application. Search uses text matching, not semantic search. The included lessons are introductory.

## Contributing

See CONTRIBUTING.md.

## License

MIT License. See LICENSE.
