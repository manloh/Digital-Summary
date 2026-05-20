import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

from digital_activity_summary_with_microsoft_office.tools.push_notification_sender import PushNotificationSenderTool





@CrewBase
class DigitalActivitySummaryWithMicrosoftOfficeCrew:
    """DigitalActivitySummaryWithMicrosoftOffice crew"""

    
    @agent
    def email_data_extraction_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["email_data_extraction_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            apps=[
                    "google_gmail/fetch_emails",
                    ],
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-flash-lite-latest",
                
                
            ),
            
        )
        
    
    @agent
    def content_processing_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["content_processing_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-flash-lite-latest",
                
                
            ),
            
        )
        
    
    @agent
    def microsoft_office_distribution_manager(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["microsoft_office_distribution_manager"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            apps=[
                    "microsoft_onedrive/list_files",
                    
                    "microsoft_onedrive/upload_file",
                    
                    "microsoft_onedrive/create_folder",
                    
                    "microsoft_onedrive/share_item",
                    
                    "microsoft_word/create_document",
                    
                    "microsoft_word/get_documents",
                    
                    "google_gmail/send_email",
                    ],
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-flash-latest",
                
                
            ),
            
        )
        
    
    @agent
    def push_notification_manager(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["push_notification_manager"],
            from_repository="push-notification-manager",
            
            
            tools=[				PushNotificationSenderTool()],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="gemini/gemini-flash-lite-latest",
                
                
            ),
            
        )
        
    

    
    @task
    def extract_digital_activity_emails_optimized(self) -> Task:
        return Task(
            config=self.tasks_config["extract_digital_activity_emails_optimized"],
            markdown=False,
            
            
        )
    
    @task
    def process_email_content_cost_optimized(self) -> Task:
        return Task(
            config=self.tasks_config["process_email_content_cost_optimized"],
            markdown=False,
            
            
        )
    
    @task
    def generate_digital_activity_summary(self) -> Task:
        return Task(
            config=self.tasks_config["generate_digital_activity_summary"],
            markdown=False,
            
            
        )
    
    @task
    def save_to_onedrive_and_send_email(self) -> Task:
        return Task(
            config=self.tasks_config["save_to_onedrive_and_send_email"],
            markdown=False,
            
            
        )
    
    @task
    def send_completion_push_notification(self) -> Task:
        return Task(
            config=self.tasks_config["send_completion_push_notification"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the DigitalActivitySummaryWithMicrosoftOffice crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


