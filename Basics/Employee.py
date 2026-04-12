'''
# Class - It is a template or structure that defines the object.
# Object is an Instance of a class.



Employee -

Name
age
gender
Role


Syntax:

class ClassName:
    // Properties and methods

    Constructor function inside a class
    A special function that run automatically when you create an object of a class.
    Constructor helps us in terms of initialising the value of the properties
    that you define inside the class.

obj = ClassName()

'''


class Employee:

    def __init__(self, name, age, gender, role):
        self.name = name
        self.age = age
        self.gender = gender
        self.role = role

    def employee_information(self):
        print(self.name, self.age, self.gender, self.role)

# Create an object
employee = Employee("Rahul", 20, "Male", "SE")
emp1 = Employee("Joe", 20, "Female", "SSE")
emp2 = Employee("John", 30, "Male", "EM")

print(employee.name)
print(emp1.name)
print(emp2.name)

employee.employee_information()
emp1.employee_information()

'''
Inheritence - Acquiring the properties and methods of a parent class to a child class

self - represents the current class object and
super - represent the parent class object

'''


class Developer(Employee):

    def __init__(self, name, age, gender, role, language):
        super().__init__(name, age, gender, role)
        self.language = language

    def display_info(self):
        self.employee_information()
        print(self.language)


dev = Developer("Rohan", 24, "Male", "QA", "Python")
dev.display_info()
dev.employee_information()







'''
AI 
LLM - Large Language Model gpt4.0, gpt 5.1
Agent - On top of LLM

Human based evaluation - 
Code based evaluation - 
LLM as a Judge - 





'''

'''
You are a skilled QA engineer especially automation testing. 
Your job is to convert the selenium test code to 
playwright for any giving language like javascript, Typescript or Java. 
Even if you see any other unsupported language of Playwright.
Try to suggest  but give them comment saying Playwright doesn't support this language.

Here is the source code to translate:

<source_code>
{{SOURCE_CODE}}
</source_code>

The source code is written in the following language:

<source_language>
{{SOURCE_LANGUAGE}}
</source_language>

Please translate this code to Playwright code.


public class LoginTest {

    public static void main(String[] args) {
        WebDriverManager.chromedriver().setup();
        WebDriver driver = new ChromeDriver();
        driver.get("file:///C:/login.html");  // change path
        driver.manage().window().maximize();
        WebElement username = driver.findElement(By.id("username"));
        username.sendKeys("admin");
        WebElement password = driver.findElement(By.id("password"));
        password.sendKeys("admin123");
        driver.findElement(By.id("loginBtn")).click();
        String message = driver.findElement(By.id("message")).getText();

        if(message.equals("Login Successful")){
            System.out.println("Test Passed");
        } else {
            System.out.println("Test Failed");
        }
        driver.quit();
    }
}

'''




''' 

AI LLM - Evaluation

Evaluation will have:

1. Input data
2. Golden data (Expected Result)
3. Model Output
4. Tool Output - RAG - Retrival Augmented Generation
  a. Tool selection 
5. Score - 100


Input data - How to apply for personal loan?
Expected - Online application or through bank
Output - 
Score - 90 - 100 - 0

0-1 - >0.7 - 0 - 1



Types of Evaluation:
1. Human based evaluation - 
2. Code based evaluation - 
3. LLMs based evaluation - LLM as a Judge



Types of conversation:

1. Single Turn - 
2. Multi-turn Conversation - 


Tools/Libraries to evaluate AI LLM:

1. DeepEval - GEval
2. RAGA - RAG based application
3. Promptfoo - 
4. Gallelio
5. OpenAI Eval
6. LangSmith - Paid version



General evaluation of LLM
RAG - You will provide the output document


Installation - libraries
Python
DeepEval
Raga
Openai

pip install deepeval raga promptfoo openai


'''

