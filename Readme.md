# 🤖 AI-Powered Small Business Digital Advisor

An AI-powered web application that helps small businesses analyze their business profiles, identify growth opportunities, receive personalized recommendations, and develop structured digital transformation roadmaps using **Generative AI, LangChain, and Large Language Models (LLMs)**.

The application uses the Groq API to generate AI-powered business insights and actionable strategies based on the information provided by users.

## 🚀 Live Application

Try the application here:

**[Open AI-Powered Small Business Digital Advisor](https://ai-powered-small-business-digital-advisor-ywu6anxsylad2ps3ncgu.streamlit.app/)**

## 📌 Project Overview

Small businesses often face challenges in understanding their current business performance, identifying areas for improvement, and adopting suitable digital technologies.

The AI-Powered Small Business Digital Advisor addresses these challenges by leveraging Generative AI to provide business-specific analysis and recommendations.

The application collects business information and processes it through LLM-powered workflows using LangChain and the Groq API.

Based on the submitted information, the system generates structured business analysis, personalized recommendations, and a step-by-step digital roadmap to support business growth and digital transformation.

## ✨ Key Features

- **Business Profile:** Collects essential business information, industry details, business goals, and current digital presence.
- **Business Analysis:** Analyzes business information and identifies strengths, challenges, and improvement opportunities.
- **Personalized Recommendations:** Generates AI-powered recommendations based on individual business requirements.
- **Digital Roadmap:** Creates a structured roadmap with actionable steps for digital transformation.
- **LLM Integration:** Uses Groq API to access Large Language Models.
- **LangChain Integration:** Organizes LLM interactions and application workflows.
- **Structured Outputs:** Uses output schemas to organize AI-generated responses.
- **Roadmap Validation:** Validates generated roadmap information for improved consistency.

## 🧠 Generative AI Development

The application follows a modular Generative AI workflow.

### 1. Business Information Collection

The application collects business-related details, including:

- Business name and industry.
- Business profile and background.
- Current business operations.
- Business goals and requirements.
- Existing digital presence.

### 2. LLM Configuration

The Groq API is integrated to access Large Language Models.

The LLM configuration is managed through `llm_config.py`, which handles environment variables and model initialization.

### 3. Prompt Engineering

Dedicated prompt modules are designed for different business advisory tasks:

- `business_analysis_prompt.py`
- `recommendation_prompt.py`
- `roadmap_prompt.py`

These prompts guide the LLM to generate relevant and structured responses for each task.

### 4. Business Analysis

The business information is processed through the business analysis service to generate insights about the business, its current situation, and potential improvement areas.

### 5. Personalized Recommendations

The recommendation service generates business-specific suggestions based on the collected information and analysis.

### 6. Digital Roadmap Generation

The roadmap service generates actionable digital transformation steps to help businesses plan and improve their digital presence.

### 7. Structured Output and Validation

Output schemas are used to organize the generated responses, while the roadmap validator checks the generated roadmap for consistency.

## 🏗️ Application Architecture

The project follows a modular architecture that separates LLM configuration, prompt engineering, business services, output schemas, and validation logic.

| Component | Responsibility |
|---|---|
| LLM Configuration | Initializes the Groq-powered language model |
| Prompt Modules | Define prompts for business analysis, recommendations, and roadmaps |
| Business Services | Process business information and generate insights |
| Output Schemas | Structure AI-generated responses |
| Roadmap Validator | Validates generated roadmap content |
| Streamlit Application | Provides the interactive user interface |

## 🖥️ Application Screenshots

### 🏠 Home Page

**Home Page 1**

![Home Page 1](Screenshots/Home_page_1.png)

**Home Page 2**

![Home Page 2](Screenshots/Home_page_2.png)

### 🏢 Business Profile

**Business Profile Page 1**

![Business Profile Page 1](Screenshots/Business_profile_page_1.png)

**Business Profile Page 2**

![Business Profile Page 2](Screenshots/Business_profile_page_2.png)

**Business Profile Page 3**

![Business Profile Page 3](Screenshots/Business_profile_page_3.png)

### 📊 Business Analysis

**Business Analysis Page 1**

![Business Analysis Page 1](Screenshots/Business_Analysis_page_1.png)

**Business Analysis Page 2**

![Business Analysis Page 2](Screenshots/Business_Analysis_page_2.png)

**Business Analysis Page 3**

![Business Analysis Page 3](Screenshots/Business_Analysis_page_3.png)

### 💡 Personalized Recommendations

**Recommendations Page 1**

![Recommendations Page 1](Screenshots/Recommendations_page_1.png)

**Recommendations Page 2**

![Recommendations Page 2](Screenshots/Recommendations_page_2.png)

**Recommendations Page 3**

![Recommendations Page 3](Screenshots/Recommendations_page_3.png)

### 🗺️ Digital Roadmap

**Digital Roadmap Page 1**

![Digital Roadmap Page 1](Screenshots/Digital_Roadmap_page_1.png)

**Digital Roadmap Page 2**

![Digital Roadmap Page 2](Screenshots/Digital_Roadmap_page_2.png)

**Digital Roadmap Page 3**

![Digital Roadmap Page 3](Screenshots/Digital_Roadmap_page_3.png)

**Digital Roadmap Page 4**

![Digital Roadmap Page 4](Screenshots/Digital_Roadmap_page_4.png)

**Digital Roadmap Page 5**

![Digital Roadmap Page 5](Screenshots/Digital_Roadmap_page_5.png)

**Digital Roadmap Page 6**

![Digital Roadmap Page 6](Screenshots/Digital_Roadmap_page_6.png)

## 📂 Repository Structure

```text
AI-Powered-Small-Business-Digital-Advisor/
│
├── Screenshots/
│   ├── Business_Analysis_page_1.png
│   ├── Business_Analysis_page_2.png
│   ├── Business_Analysis_page_3.png
│   ├── Business_profile_page_1.png
│   ├── Business_profile_page_2.png
│   ├── Business_profile_page_3.png
│   ├── Digital_Roadmap_page_1.png
│   ├── Digital_Roadmap_page_2.png
│   ├── Digital_Roadmap_page_3.png
│   ├── Digital_Roadmap_page_4.png
│   ├── Digital_Roadmap_page_5.png
│   ├── Digital_Roadmap_page_6.png
│   ├── Home_page_1.png
│   ├── Home_page_2.png
│   ├── Recommendations_page_1.png
│   ├── Recommendations_page_2.png
│   └── Recommendations_page_3.png
│
├── models/
│
├── parsers/
│
├── prompts/
│   ├── business_analysis_prompt.py
│   ├── recommendation_prompt.py
│   └── roadmap_prompt.py
│
├── services/
│   ├── business_service.py
│   ├── recommendation_service.py
│   └── roadmap_service.py
│
├── tests/
│   ├── test_business_analysis.py
│   ├── test_complete_workflow.py
│   ├── test_groq.py
│   ├── test_recommendations.py
│   └── test_structured_analysis.py
│
├── utils/
│   └── roadmap_validator.py
│
├── llm_config.py
├── output_schemas.py
├── .env.example
├── .gitignore
├── app.py
└── requirements.txt
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| LangChain | LLM integration and workflow development |
| Groq API | Large Language Model inference |
| LLMs | Business analysis and content generation |
| Prompt Engineering | Designing task-specific prompts |
| Structured Output Schemas | Organizing AI-generated responses |
| Streamlit | Interactive web application |
| Python-dotenv | Managing environment variables |
| Pytest | Testing application components and workflows |

## ⚙️ Installation and Execution

Follow these steps to run the project locally.

### 1. Clone the Repository

```bash
git clone https://github.com/Maneesha7777/ai-powered-small-business-digital-advisor.git
```

### 2. Navigate to the Project Directory

```bash
cd ai-powered-small-business-digital-advisor
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows:

```bash
venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the project root directory and add your Groq API credentials.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_groq_model
```

Replace the placeholders with your actual API key and configured model.

**Note:** Never upload your actual API key or `.env` file to GitHub.

### 7. Run the Streamlit Application

```bash
streamlit run app.py
```

The application will open in your default browser.

## 🔄 Project Workflow

```text
       Business Information
                |
                v
          Business Profile
                |
                v
         LLM Configuration
                |
                v
          Prompt Engineering
                |
                v
          LangChain + Groq
                |
        +-------+-------+
        |       |       |
        v       v       v
     Business  Personalized  Digital
     Analysis  Recommendations Roadmap
        |       |       |
        +-------+-------+
                |
                v
       Structured AI Outputs
                |
                v
       Roadmap Validation
                |
                v
       Business Insights and
       Actionable Recommendations
```

## 🧪 Testing

The project includes dedicated test modules to validate different components and application workflows.

Test modules include:

- Business analysis testing.
- Recommendation generation testing.
- Groq API integration testing.
- Structured analysis testing.
- Complete workflow testing.

Run the test suite using:

```bash
pytest tests/
```

## 🔮 Future Improvements

- Integrate additional LLM providers.
- Improve recommendation quality through advanced prompt engineering.
- Introduce conversational business assistance.
- Add business performance tracking and analytics.
- Expand digital roadmap customization.
- Incorporate additional business intelligence features.

## 👩‍💻 Author

**Maneesha Gourigari**

Final-Year Artificial Intelligence and Machine Learning Student.

- **GitHub Profile:** [Maneesha7777](https://github.com/Maneesha7777)
- **LinkedIn:** [Connect with me](https://www.linkedin.com/in/maneesha-gourigari/)

## 🙏 Acknowledgements

I would like to express my sincere gratitude to **Mr. Upendar Muthyala Sir and Mr. Rakesh Uppalari Sir** for their valuable guidance, encouragement, and continuous support throughout this project.

Special thanks to **Innomatics Research Labs** for providing me with the opportunity to learn, explore, and gain hands-on experience in Artificial Intelligence, Machine Learning, and Generative AI.

---

⭐ If you find this project interesting, consider giving the repository a star!
