import os
import time
import requests
from getpass import getpass

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def display_header():
    clear_screen()
    print('\n\x1b[1;92m' + '='*50 + '\x1b[0m')
    print('\x1b[1;92m   FACEBOOK PROFESSIONAL MODE PUBLIC POST TOOL   \x1b[0m')
    print('\x1b[1;92m' + '='*50 + '\x1b[0m')
    print('\x1b[1;97mOwner     : Bryson\x1b[0m')
    print('\x1b[1;97mFB UID    : 61578130127315\x1b[0m')
    print('\x1b[1;97mGitHub    : bryyot\x1b[0m')
    print('\x1b[1;92m' + '='*50 + '\x1b[0m\n')

def get_user_id(access_token):
    try:
        url = f'https://graph.facebook.com/v18.0/me?access_token={access_token}'
        response = requests.get(url)
        if response.status_code == 200:
            return response.json().get('id')
        return None
    except:
        return None

def auto_post_public():
    display_header()
    
    # Get hidden access token input
    token = getpass('\x1b[1;91mEnter your Facebook access token (hidden): \x1b[0m')
    
    # Verify token works with professional account
    user_id = get_user_id(token)
    if not user_id:
        print("\x1b[1;91mInvalid token or couldn't verify account\x1b[0m")
        input("\n\x1b[1;97mPress Enter to continue...\x1b[0m")
        return
    
    # Get post content
    message = input('\x1b[1;91mEnter the post message: \x1b[0m')
    
    # Get posting interval (default 30 seconds)
    try:
        interval = int(input('\x1b[1;91mEnter posting interval in seconds (default 30): \x1b[0m') or 30)
    except:
        interval = 30
    
    # Get number of posts to make
    try:
        num_posts = int(input('\x1b[1;91mEnter number of posts to make (0 for unlimited): \x1b[0m') or 1)
    except:
        num_posts = 1
    
    # Confirmation
    cont = input(f"\n\x1b[1;91mPost '{message}' PUBLICLY to your professional account every {interval} seconds? (yes/no): \x1b[0m").lower()
    if cont != 'yes':
        return
    
    # Start posting
    post_count = 0
    try:
        while True:
            try:
                url = f"https://graph.facebook.com/v18.0/{user_id}/feed"
                params = {
                    'message': message,
                    'access_token': token,
                    'published': 'true',
                    'privacy': '{"value":"EVERYONE"}',  # This makes the post public
                }
                response = requests.post(url, params=params)
                
                if response.status_code == 200:
                    post_id = response.json().get('id')
                    print(f"\x1b[1;92mSUCCESS: Public post created at {time.strftime('%H:%M:%S')}")
                    print(f"Post ID: {post_id}\x1b[0m")
                else:
                    error_msg = response.json().get('error', {}).get('message', 'Unknown error')
                    print(f"\x1b[1;91mERROR: Failed to create public post (Status: {response.status_code})")
                    print(f"Facebook error: {error_msg}\x1b[0m")
                    # Try again with different privacy parameter format if first attempt fails
                    params['privacy'] = 'EVERYONE'
                    response = requests.post(url, params=params)
                    if response.status_code == 200:
                        print("\x1b[1;92mSUCCESS: Public post created on second attempt\x1b[0m")
                
            except Exception as e:
                print(f"\x1b[1;91mError posting: {str(e)}\x1b[0m")
            
            post_count += 1
            if num_posts > 0 and post_count >= num_posts:
                break
                
            print(f"\x1b[1;97mWaiting {interval} seconds before next post...\x1b[0m")
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n\x1b[1;91mAuto-posting stopped by user\x1b[0m")
    
    print("\n\x1b[1;92mAuto-posting completed!\x1b[0m")
    input("\n\x1b[1;97mPress Enter to continue...\x1b[0m")

if __name__ == "__main__":
    while True:
        try:
            auto_post_public()
        except KeyboardInterrupt:
            print("\n\x1b[1;91mTool stopped by user\x1b[0m")
            break
        except Exception as e:
            print(f"\x1b[1;91mError: {str(e)}\x1b[0m")
            input("\n\x1b[1;97mPress Enter to continue...\x1b[0m")
