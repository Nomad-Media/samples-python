## Prerequisites

- Pip

> 📘 Note
> 
> You can download pip [here](https://pip.pypa.io/en/stable/installation/).

## Nomad SDK PIP

To learn how to download and setup the nomad sdk pip, go to [Nomad SDK PIP](https://github.com/Nomad-Media/nomad-sdk/tree/main/nomad-sdk-pip).

## Login

To login, enter 1 for the login function. The sample logs in using the credentials in your config file. If the login credentials are incorrect, you will get a message saying that the login credentials are incorrect.

> 📘 Note
> 
> For more information about the API call used go to [Login](https://developer.nomad-cms.com/docs/login)

## Refresh Token

To refresh your token, enter "refresh" when prompted. You will then get a new token.

![](images/refresh-token.png)

> 📘 Note
> 
> For more information about the API call used go to [Refresh Token](https://developer.nomad-cms.com/docs/refresh-token)

## Forgot Password

To reset your password, enter "reset". You will then get sent an email with your new token.

![](images/forgot-password.png)

![](images/forgot-password-email.png)

> 📘 Note
> 
> For more information about the API call used go to [Forgot Password](https://developer.nomad-cms.com/docs/forgot-password)

## Reset Password

If you got the 6 digit code enter "y" when prompted "Did you receive the 6 digit code (y/n)". Enter the 6 digit code and the new password you want and if you inputted the correct code, you will get a message saying that your password has reset.

![](images/reset-password.png)

If you didn't get the email enter "n" when prompted. This will send another authentication email with a new code.

> 📘 Note
> 
> For more information about the API call used go to [Reset Password](https://developer.nomad-cms.com/docs/reset-password)

## Logout

To logout, enter logout at the prompt. You will receive a message stating that you successfully logged out.

![](images/logout.png)

> 📘 Note
> 
> For more information about the API call used go to [Logout](https://developer.nomad-cms.com/docs/logout)

## Authenticate With SSO

To authenticate with SSO, enter 5 for the authenticate_with_sso function. Then enter the SSO redirect url, or leave it blank and enter the SSO provider, code, state, and session state. If the SSO parameters are valid, you will get a message saying that the SSO authentication was successful.