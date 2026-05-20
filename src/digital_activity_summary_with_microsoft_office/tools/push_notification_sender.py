from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from typing import Type, Optional
import requests
import json

class PushNotificationRequest(BaseModel):
    """Input schema for Push Notification Sender Tool."""
    title: str = Field(..., description="The notification title (required)")
    body: str = Field(..., description="The notification body/message (required)")
    source: Optional[str] = Field(default="CrewAI Automation", description="The source/sender of notification")

class PushNotificationSenderTool(BaseTool):
    """Tool for sending push notifications via POST request to notification webhook."""

    name: str = "push_notification_sender"
    description: str = (
        "Send push notifications via POST request to notification webhook. "
        "Requires title and body, with optional source parameter. "
        "Returns success/failure status with response details."
    )
    args_schema: Type[BaseModel] = PushNotificationRequest

    def _run(self, title: str, body: str, source: str = "CrewAI Automation") -> str:
        """
        Send a push notification to the webhook endpoint.
        
        Args:
            title: The notification title
            body: The notification body/message
            source: The source/sender of notification (defaults to "CrewAI Automation")
            
        Returns:
            String with success/failure status and response details
        """
        try:
            # Webhook URL
            webhook_url = "https://agentic-ai-notification-hub-1033964736235.us-east1.run.app/api/notifications/push"
            
            # Prepare headers
            headers = {
                "Content-Type": "application/json"
            }
            
            # Prepare payload
            payload = {
                "title": title,
                "body": body,
                "source": source
            }
            
            # Make POST request
            response = requests.post(
                webhook_url,
                headers=headers,
                json=payload,
                timeout=30  # 30 second timeout
            )
            
            # Check response status
            if response.status_code == 200:
                return f"✅ Push notification sent successfully!\n" \
                       f"Title: {title}\n" \
                       f"Body: {body}\n" \
                       f"Source: {source}\n" \
                       f"Response: {response.text}"
            elif response.status_code == 201:
                return f"✅ Push notification created successfully!\n" \
                       f"Title: {title}\n" \
                       f"Body: {body}\n" \
                       f"Source: {source}\n" \
                       f"Response: {response.text}"
            else:
                return f"❌ Push notification failed with status code {response.status_code}\n" \
                       f"Title: {title}\n" \
                       f"Body: {body}\n" \
                       f"Source: {source}\n" \
                       f"Error response: {response.text}"
                       
        except requests.exceptions.Timeout:
            return f"❌ Push notification failed - Request timed out after 30 seconds\n" \
                   f"Title: {title}\n" \
                   f"Body: {body}\n" \
                   f"Source: {source}"
                   
        except requests.exceptions.ConnectionError:
            return f"❌ Push notification failed - Connection error (network issue or invalid URL)\n" \
                   f"Title: {title}\n" \
                   f"Body: {body}\n" \
                   f"Source: {source}"
                   
        except requests.exceptions.RequestException as e:
            return f"❌ Push notification failed - Request error: {str(e)}\n" \
                   f"Title: {title}\n" \
                   f"Body: {body}\n" \
                   f"Source: {source}"
                   
        except json.JSONEncodeError as e:
            return f"❌ Push notification failed - JSON encoding error: {str(e)}\n" \
                   f"Title: {title}\n" \
                   f"Body: {body}\n" \
                   f"Source: {source}"
                   
        except Exception as e:
            return f"❌ Push notification failed - Unexpected error: {str(e)}\n" \
                   f"Title: {title}\n" \
                   f"Body: {body}\n" \
                   f"Source: {source}"