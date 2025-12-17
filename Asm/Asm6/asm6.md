# CSCI3100: Software Engineering: Assignment 6

Questions are formatted as “ **Q<number>** text [<number> marks]”. Answer in approximately 1-2 sentences with reasonable content for 5 marks, unless otherwise specified.

Rules:
- “Duck-typing” is prohibited.
- Built-in function cannot be overridden, except__init__().
- Only built-in libraries may be used.

A talented student at a secondary school has developed an advanced intelligent Prescription Checking System in just two months. This system aims to improve patient safety, ensure compliance, and simplify the medication management process in healthcare. It verifies that prescriptions are valid, accurate, and safe for patients, reducing errors and preventing harmful drug interactions. The system incorporates artificial intelligence and machine learning, enabling it to learn from past records and apply that knowledge to future cases. It is reported that the system can achieve an accuracy of 99%. How impressive.

As a future engineer and CSCI3100 student who values the truth and has undergone rigorous training in software engineering for months, you find it hard to believe that such a system could be developed solo within just two months. To explore this further, you are planning to design and implement the system yourself to determine whether it is feasible or not.

Requirements of the system are given below:
- **REQ1** Users can upload prescriptions for validation through a web interface hosted on a central server behind an API gateway.
- **REQ2** The central server processes the uploaded prescriptions and validates them using a neural network model.
- **REQ3** The system features a neural network model responsible for prescription validation, which can be retrained with new data.
- **REQ4** Developers will use a separate interface to submit new data for training and to monitor the training process.
- **REQ5** Training data will be pre-processed using a series of filters to clean and remove outliers.
- **REQ6** The cleansed training data will be used to retrain the existing neural network model on a dedicated training server.
- **REQ7** The training server looks for new training data and initiates the retraining of the neural network model regularly.
- **REQ8** A secure database will store all user-uploaded prescriptions, validation results, and the training datasets.
- **REQ9** A logging and monitoring service will track actions from various services, maintaining audit trails for security and performance assessment.

Your team plans to use the “pipe-and-filter” design for a series of filters to tidy up the new training data (REQ5). This design allows the filters to be rearranged in any order without altering the overall code structure.

The filters will be created as functions of various classes within a single software program. The way the filters are linked together can be set up using a configuration file before the program starts. Each filter can be identified by its name for configuration. Assume the filters will not be run in parallel.

The program will first create a configuration object. This object reads the configuration file and returns the created and linked filter objects. The filters will then be executed by a "filter runner” (aka. the pipeline).

The data structure representing a piece of training data is fixed and is as follows:
```
from datetime import datetime
from typing import Dict

class DataMetadataType:
   # Standard metadta types
   DATA_METADATA_CREATION_TIME ="creation_time"
   DATA_METADATA_MODIFIED_TIME ="modified_time"

class Data:
   # Data for training
   # The objects of this class will be processed by a series of filters known as the "pipeline"
   # The pipeline will be configured dynamically

   # NOTE: Fixed design, do not modify
   def __init__(self, content: str, metadata: Dict[str, str]):
      # Private data members; do not access them directly outside this class
      self._content= content # The actual content of the data, will be modified by the filters
      self._metadata = metadata # The metadata key-value pairs, such as data origin, creation time, and modified time

      # Set creation time
      self._metadata[DataMetadata.DATA_METADATA_CREATION_TIME] = str(datatime.now())

   def get_content(self)-> str:
      return self._content

   def set_content(self, content: str) -> None:
      self._content= content
      # Don't forget to update the modified time accordingly
      self._metadata[DataMetadata.DATA_METADATA_MODIFIED_TIME] = str(datatime.now())
```
The syntax for each line in the configuration file for setting up the filter chain is as follows:
```
<filter_name>[ -> <filter_name>]<newline>
```
- <filter_name>is the name of the filter and must not have any spaces.
- Anything in[]is optional. That means it is possible to have only one filter on a line (in this case, the pipeline has only one filter).
- One relationship is defined on each line, and ended by a newline character.

For example, a filter chain with just one filter for converting all characters in the content to upper case looks like this:
```
upper_case
```

For a filter chain with three filters that makes all characters in the content uppercase and
removes the last two characters from the data, it looks like this:
```
upper_case -> remove_the_last_character
remove_the_last_character -> remove_the_last_character
```

Q1 Please provide a UML class diagram that outlines your design for the classes representing the filters, the pipeline for executing the filters, and the filter configuration. The more flexible your design, the more marks you will receive. [30 marks]
(Marking Scheme:
Design of the filters and the pipeline system for running the filters:
- Very flexible [15 marks]
- Quite flexible [10 marks]
- Not flexible [5 marks]

Design of the filter configuration system:
- Very flexible [15 marks]
- Quite flexible [10 marks]
- Not flexible [5 marks] 
)

Q2 Your team has decided to follow an iterative and agile development approach. You will first create the code skeleton by defining all the data structures, their public functions, and their relationships, and leaving the detailed implementation for later iterations.

For the class(es) related to filter configuration, you want to avoid implementing the actual function to parse the configuration file in the code skeleton. Instead, you want to create a
“mock configuration class” that returns “mock filters” to check that the classes in the code skeleton can connect correctly. For example, the mock configuration class could look like this (emphasis: just an example, you will have your own design):

```
# Incomplete code snippet

class MockUpperCase(Filter):
   # No actual implementation, just a mock for testing

   def process_data(data: Data):
      # A function that this mock object must implement
      pass
class MockRemoveLastCharacter(Filter):
   # No actual implementation, just a mock for testing

   def process_data(data: Data):
      # A function that this mock object must implement
      pass

class MockConfig(Config):
   # Mock config just for testing

   def parse_and_create_filter_chain(config_file_name: str) -> [Filter]:
      # Assume the given config file has been parsed
      upper_case = MockUpperCase()
      remove_last_char =MockRemoveLastCharacter()
      return [upper_case, remove_last_char, remove_last_char]
```

Please provide a sample code skeleton implementation of all the data structures based on your design in Q1 in Python. This should include two mock concrete filters, and the code for setting up a sample filter pipeline environment in the “main function”. Save your Python code in q2.py. [40 marks]

**Q3** Suppose now you have fixed the design of another data structure to model sensitive data, listed as follows:
```
class SensitiveData:
   # Sensitive Data for training
   #  The objects of this class will be processed by a series of filters known as the "pipeline".
   # The pipeline will be configured dynamically.

   # NOTE: Fixed design, do not modify
   def __init__(self, content: str):
      # Private data members; do not access them directly outside this class
      self._sensitive_content =content

   def get_content(self)-> str:
      return self._sensitive_content

   def set_content(self, content: str) -> None:
      self._sensitive_content =content
```
How can the functions (the filters) designed for Data be applied to SensitiveData? Please illustrate your ideas with some Python code. Save your code in q3,py. [20 marks]

**Q4** Your anxiety is increasing as you work on this software. You have a big question in your heart: “How can we obtain the data for training...and in two months? Can we really use patient data to develop our system?” Please share your thoughts. [10 marks]