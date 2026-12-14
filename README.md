# Deep Learning, term 2/2026: notebooks and homework

The notebooks of the course, opened in Google Colab from the course site, and a folder
for each homework.

For the notebooks you do not need to use GitHub yourself: open a topic on the course site
and choose **Open in Colab**, then **File → Save a copy in Drive**.

## Homework

Each homework has a folder of its own, named after the homework, with one file for each
Python question. A folder arrives when its homework is released. To hand in from GitHub,
create a repository of your own from this template, connect it to the course on the
course site, and push your answers in the homework's folder. The site reads that folder
at the deadline and never writes to your repository. The brief of each homework on the
course site says which files it looks for. Each homework's folder also holds a few sample
tests in `tests/test_sample.py`, which you can run yourself (the capstone has none).

| Folder | Homework |
|---|---|
| `tensors-and-networks/` | Homework 1: tensors and first networks |
| `optimisation-and-classification/` | Homework 2: optimisation, backpropagation and classification |
| `classifiers-and-cnns/` | Homework 3: classifiers and convolutional networks |
| `transfer-and-review/` | Homework 4: transfer learning and review |
| `rnns-and-lstms/` | Homework 5: RNNs and LSTMs |
| `sequence-and-representation/` | Homework 6: sequence models and representations |
| `seq2seq-and-llms/` | Homework 7: sequence-to-sequence models and LLMs |
| `capstone/` | The capstone: where its two PDFs go, if you hand in from GitHub |

## Notebooks

| Notebook | Goes with |
|---|---|
| `lectures/intro-to-deep-learning/first-pytorch-exercise.ipynb` | Lecture 1, "Lab: your first model on Colab" |
| `lectures/tensors/lab-tensors-and-data.ipynb` | Lecture 2, "Lab: from a table and images to batches" |
| `lectures/optimisation-backprop/lab-backprop-and-optimisers.ipynb` | Lecture 3, "Lab: your own backward pass" |
| `lectures/classification/lab-first-classifier.ipynb` | Lecture 4, "Lab: your first classifier, start to finish" |
| `lectures/lab-classifier/lab-build-and-train.ipynb` | Lecture 5, "Lab: build, train, diagnose, fix" |
| `lectures/cnn/lab-first-cnn.ipynb` | Lecture 6, "Lab: a CNN against a fully-connected network" |
| `lectures/transfer/lab-adapt-a-resnet.ipynb` | Lecture 8, "Lab: adapt a pretrained ResNet" |
| `lectures/rnn-cell/lab-name-generator.ipynb` | Lecture 9, "Lab: a character-level name generator" |
| `lectures/rnn-training/lab-gradients-through-time.ipynb` | Lecture 10, "Lab: watch gradients, clip them, train in chunks" |
| `lectures/lab-sequence/lab-train-a-sequence-model.ipynb` | Lecture 11, "Lab: a language model on real text, end to end" |
| `lectures/encoder-decoder/autoencoders.ipynb` | Lecture 12, "Autoencoders: bottlenecks and reconstruction" (a demo, nothing to fill in) |
| `lectures/encoder-decoder/lab-sequence-encoder.ipynb` | Lecture 12, "Lab: a sentence encoder, its neighbours and a probe" |
| `lectures/seq2seq/lab-write-attention.ipynb` | Lecture 13, "Lab: write the attention step" |
| `lectures/decoder-only-llms/lab-small-gpt.ipynb` | Lecture 14, "Lab: complete and sample from a small GPT" |

## Data

Small public datasets used by the notebooks. The Lecture 2 notebook carries its own copy
of both, so it runs without this folder. The Lecture 3 notebook generates its own data.
The Lecture 4 notebook downloads the full Fashion-MNIST (70,000 images, Zalando Research,
MIT licence) with `torchvision` when it runs; nothing of it is stored here. The Lecture 5
notebook downloads the same dataset in the same way, and so does the Lecture 6 notebook.
The Lecture 8 notebook downloads the "flower photos" of the TensorFlow examples (3,670
photos from Flickr in five classes, CC BY 2.0; the photographers are listed in the
archive's `LICENSE.txt`) and the ImageNet weights of ResNet-18 from `torchvision` when it
runs; nothing of either is stored here.
The Lecture 9 notebook carries its own copy of the names, so it runs without this folder.
The Lecture 10 notebook downloads the plays of Shakespeare (public domain; the 1.1 MB
plain-text file of the TensorFlow tutorials) when it runs; nothing of it is stored here.
The Lecture 11 notebook downloads the News Aggregator dataset of the UCI Machine Learning
Repository (F. Gasparetti, 2016; news headlines of 2014; public domain according to its
readme, CC BY 4.0 according to the repository) when it runs; nothing of it is stored here.
Homework 5 downloads the "Human Activity Recognition Using Smartphones" dataset of the UCI
Machine Learning Repository (Anguita, Ghio, Oneto, Parra and Reyes-Ortiz, 2013; CC BY 4.0
according to the repository, and its own readme asks for the citation and forbids
commercial use) through `rnns-and-lstms/har_data.py` when a student runs it; nothing of it
is stored here.
The Lecture 12 demo uses the 1,797 small handwritten digits that come with scikit-learn (the
test set of the UCI Optical Recognition of Handwritten Digits dataset, Alpaydin and Kaynak,
1998). The Lecture 12 lab downloads two datasets of the UCI Machine Learning Repository when
it runs: the News Aggregator headlines (Gasparetti, 2016; public domain according to its
readme, CC BY 4.0 according to the repository) and the SMS Spam Collection (Almeida and
Gómez Hidalgo, 2011; CC BY 4.0); nothing of either is stored here.
The Lecture 13 notebook generates its own data (written dates and their normalised form);
it downloads nothing.
The Lecture 14 notebook holds its data inside it: 5,000 common first names from the
baby-names open data of the US Social Security Administration (the year 2018), as
collected in the `names.txt` file of the open-source *makemore* project (MIT licence). It
downloads nothing.
The build of Homework 6 downloads the "Sentiment Labelled Sentences" dataset of the UCI
Machine Learning Repository (Kotzias, Denil, de Freitas and Smyth, 2015; 3,000 sentences
from reviews on amazon.com, imdb.com and yelp.com; CC BY 4.0) when
`sequence-and-representation/review_data.py` runs; nothing of it is stored here.

| File | What it is | Source and licence |
|---|---|---|
| `data/penguins.csv` | 342 penguins: species, island and four measurements (the rows of the original 344 that have all four) | Palmer penguins, Gorman, Williams and Fraser (2014), from the `palmerpenguins` package; CC0 |
| `data/fashion-mnist-64.npz` | 64 grey images, 28 × 28, `uint8`, with their class numbers: the first 64 test images | Fashion-MNIST, Zalando Research; MIT licence |
| `data/names.txt` | 5,000 first names in lower case, one on each line: the most common girls' names and the most common boys' names of the source list, taken in turn (a name in both is kept once) | Baby names from Social Security card applications, national data for 2018, US Social Security Administration (open data); as collected in `names.txt` of the makemore project, MIT licence |
