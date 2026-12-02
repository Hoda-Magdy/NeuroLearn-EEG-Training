# NeuroLearn

Mind Over Machine’s gamified training program for brain-computer interface (BCI) control. The aim is to compare training methods, raise the level of control a new user can reach, and show that control on a continuous task: piloting a mini-car or another small robot.

This repository is the public home of that project. It is an expression of interest for the WeBios and Arabs in Neuroscience biomedical-sensing hackathon, expected in early 2027 (online training, then an in-person event in Egypt). The form does not confirm a place, travel support, or equipment. There is no completed experiment and no performance number in this repository yet.

## Question

Standard motor-imagery BCIs leave a substantial share of new users without usable control. That limit is often called BCI illiteracy. Mind Over Machine asks whether a gamified training protocol can move a naive user from weak control to continuous control of a simple robot, and which training method does that better.

Biomedical signals are the control input. EEG is the modality the team plans to start with. EOG or EMG can be added if the training shows they make the task more reliable. The thing being built is the training application, not a new headset.

## Why this is useful

BCI demonstrations often assume the user can already produce a clean control signal. Many people cannot. A low-cost training game that teaches the skill, then asks the user to drive a physical demo, does two jobs: it makes the technology usable for more people, and it gives later research a user who can actually hold control. The same training loop can be pointed at other skills without rebuilding the hardware.

## Team

Mind Over Machine. Six people, based in Egypt, across The American University in Cairo and the Arab Academy for Science, Technology and Maritime Transport.

| Name | Background |
| --- | --- |
| Mazen Nassef | Junior, psychology, minors in behavioral neuroscience and bioinformatics. Python, C++, JavaScript. Original research prepared for conferences and journals. |
| Sarah Dessouky | Senior, psychology, minors in behavioral neuroscience and business administration. Academic research. |
| Hoda Hussein | Senior, computer engineering, minors in behavioral neuroscience and mathematics. Programming, machine learning, signal processing, embedded systems, and data science. Research in biomedical engineering, hardware security, and behavioral neuroscience. |
| Holy Seweify | Junior, psychology, minors in theatre and behavioral neuroscience. Psychological research and psychosocial programs with children aged 6–12 at Safe Egypt. |
| Ziad Ashraf | Fourth-year medicine at AAST. Neuroscience I and II. Medical research. |
| Mahmoud Hamido | Fourth-year medicine at AASTMT. Neuroscience I (first in his class) and Neuroscience II (top ten). Medical research and conferences. |

Roles inside the build are not assigned yet. Hoda’s part is the software that turns a neural signal into a control output: processing, decoding, and the link to the robot.

## Mentors

**Dr. Eman Khalil** — founder of the Egyptian Neuroscience Network and Adjunct Assistant Professor at AUC. Primary contact: emankhalil@aucegypt.edu. EEG preprocessing and analysis, machine learning on neural signals, and brain-connectivity analysis in Python, MNE-Python, and MATLAB. EEG work on the MINDIG project in France. Supervisor of the NeuroNexus team in the 2026–2027 Neuromatch Impact Scholars Program. Parkinson’s disease work on functional connectivity and disease stratification. Co-organized CuttingEEG practical training in Egypt (33 participants from more than 20 institutions) and NeuroInsight fNIRS neurofeedback training.

Profiles: [LinkedIn](https://www.linkedin.com/in/emankhalil-auc-x0088/), [ENN founding members](https://egyneuronet.com/people/founding-members).

**Dr. Athanasios Kokkinakis** — Assistant Professor of Psychology at AUC. M.Sc. in Cognitive Neuroscience and Ph.D. in Computer Science, University of York. EEG and MEG, including event-related potentials, steady-state visual evoked potentials, neural decoding, and multivariate pattern analysis. MNE for preprocessing and decoding. Python, MATLAB, and eye-tracking.

Profiles: [Google Scholar](https://scholar.google.com/citations?user=_LK7D3sAAAAJ&hl=en), [LinkedIn](https://www.linkedin.com/in/athanasios-kokkinakis-8b79101a4).

Selected work:

- Kokkinakis, A. V., Guo, J., Han, N. T., and Cao, L. Neural mechanisms of the Ebbinghaus illusion: testing the attentional theory with steady-state visual evoked potentials and rapid invisible frequency tagging. Under preparation.
- Han, N. T., Yan, T., Zhuang, R., Kokkinakis, A. V., and Cao, L. (2025). Sensory attenuation of ERP responses is modulated by the sense of action timing control. *Psychophysiology*, 62(9), e70134.
- Simpson, M. I., Johnson, S. R., Prendergast, G., Kokkinakis, A. V., Johnson, E., Green, G. G., and Johnston, P. J. (2015). MEG adaptation resolves the spatiotemporal characteristics of face-sensitive brain responses. *Journal of Neuroscience*, 35(45), 15088–15096.

## Where the team is starting

Members have trained in psychology, behavioral neuroscience, bioinformatics, computer engineering, mathematics, and medicine, and have presented original research, including neuroscience research.

Team members have collected ECG and EMG during medical training, and EEG for a study of sleep deprivation and concentration in medical students. Hospitals named on the expression of interest: Elite, 57357, Mabaret el Asafra, Saraya, and a site written there as “in alte Georgia.” That dataset is not published. The team has not named a portable headset it already holds. Organizers are considering on-site Muse access at AUC in Cairo or AASTMT in Alexandria. The team’s travel origin for an in-person event is New Cairo.

The expression of interest still links to [Mazen-Nassef/NeuroLearn-EEG-Training](https://github.com/Mazen-Nassef/NeuroLearn-EEG-Training), which on 2 December 2026 contained only a title line. This repository is the project that link should point to.

## Scoring continuous control

`neurolearn.scoring` defines “better control” before any session is run.

- `tracking_rmse` is the root mean squared error between the command and the target path. A perfect track is 0.
- `fraction_inside` is the share of samples inside a lane or target band. For evenly spaced samples, that share is the fraction of time on target.

Both functions score the car or cursor, not the EEG. No user has been scored.

Run the checks from the repository root:

```bash
python3 -m unittest discover -s tests
```

## What lands next

1. The outcome definition is in `neurolearn/scoring.py`. The training conditions themselves are not chosen yet.
2. A reproducible processing path (Python, MNE) for the signal the team actually records or is given. Public sample data is fine for the first pipeline test, and will be labeled as sample data.
3. A decoder whose output is a control signal, with the evaluation written next to the figure.
4. The game or robot demo, only after that control signal exists.

## What this repository does not claim

No user has been trained. No mini-car has been driven from a brain signal. No accuracy, bitrate, or comparison between training methods is reported. Checkbox items on the expression of interest that were left as “N/A” (a named headset, a published dataset, a finished multimodal pipeline) are not described here as done.
