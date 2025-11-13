import base64
import requests
from typing import Optional
from pathlib import Path
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

class GitHubImageStorage:
    """Upload and manage images on GitHub repository."""
    
    def __init__(self):
        # GitHub Configuration (add these to your .env file)
        self.token = settings.github_token
        self.repo_owner = settings.github_repo_owner
        self.repo_name = settings.github_repo_name
        self.branch = settings.github_branch
        self.base_path = "images"
        
        if not all([self.token, self.repo_owner, self.repo_name]):
            logger.warning("GitHub storage not configured. Images will be stored locally.")
            self.enabled = False
        else:
            self.enabled = True
    
    def upload_image(self, file_content: bytes, file_name: str, folder: str = "") -> Optional[str]:
        #Upload image to GitHub repository.
        if not self.enabled:
            logger.warning("GitHub storage disabled. Image not uploaded.")
            return None
        
        try:
            # Construct file path
            if folder:
                file_path = f"{self.base_path}/{folder}/{file_name}"
            else:
                file_path = f"{self.base_path}/{file_name}"
            
            # Encode content to base64
            content_base64 = base64.b64encode(file_content).decode('utf-8')
            
            # GitHub API URL
            api_url = f"https://api.github.com/repos/{self.repo_owner}/{self.repo_name}/contents/{file_path}"
            
            # Prepare request
            headers = {
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            }
            
            data = {
                "message": f"Upload {file_name}",
                "content": content_base64,
                "branch": self.branch
            }
            
            # Upload to GitHub
            response = requests.put(api_url, headers=headers, json=data)
            
            if response.status_code in [201, 200]:
                # Get raw content URL
                raw_url = f"https://raw.githubusercontent.com/{self.repo_owner}/{self.repo_name}/{self.branch}/{file_path}"
                logger.info(f"✓ Image uploaded to GitHub: {raw_url}")
                return raw_url
            else:
                logger.error(f"✗ GitHub upload failed: {response.status_code} - {response.text}")
                return None
        
        except Exception as e:
            logger.error(f"✗ Error uploading to GitHub: {str(e)}")
            return None
    
    def delete_image(self, file_path: str) -> bool:
        #Delete image from GitHub repository.
        if not self.enabled:
            logger.warning("GitHub storage disabled. Image not deleted.")
            return False
        
        try:
            # Extract path from URL if full URL is provided
            if file_path.startswith("http"):
                # Extract path from raw.githubusercontent.com URL
                parts = file_path.split(f"/{self.branch}/")
                if len(parts) == 2:
                    file_path = parts[1]
            
            # GitHub API URL
            api_url = f"https://api.github.com/repos/{self.repo_owner}/{self.repo_name}/contents/{file_path}"
            
            # Get file SHA (required for deletion)
            headers = {
                "Authorization": f"token {self.token}",
                "Accept": "application/vnd.github.v3+json"
            }
            
            response = requests.get(api_url, headers=headers)
            
            if response.status_code != 200:
                logger.error(f"✗ Failed to get file SHA: {response.status_code}")
                return False
            
            sha = response.json().get("sha")
            
            # Delete file
            data = {
                "message": f"Delete {file_path}",
                "sha": sha,
                "branch": self.branch
            }
            
            delete_response = requests.delete(api_url, headers=headers, json=data)
            
            if delete_response.status_code == 200:
                logger.info(f"✓ Image deleted from GitHub: {file_path}")
                return True
            else:
                logger.error(f"✗ GitHub delete failed: {delete_response.status_code}")
                return False
        
        except Exception as e:
            logger.error(f"✗ Error deleting from GitHub: {str(e)}")
            return False
    
    def update_image(self, old_file_path: str, new_file_content: bytes, new_file_name: str, folder: str = "") -> Optional[str]:
        #Update image (delete old, upload new).        
        # Delete old image
        if old_file_path:
            self.delete_image(old_file_path)
        
        # Upload new image
        return self.upload_image(new_file_content, new_file_name, folder)

# Global instance
github_storage = GitHubImageStorage()