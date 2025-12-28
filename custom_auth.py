"""
Custom authentication for Swagger compatibility.
"""
from rest_framework.authentication import TokenAuthentication
from rest_framework import exceptions


class FlexibleTokenAuthentication(TokenAuthentication):
    """
    Custom token authentication that accepts both:
    - Authorization: Token <token>
    - Authorization: <token> (without Token prefix)
    """

    def authenticate_credentials(self, key):
        # First try the standard Token authentication
        try:
            return super().authenticate_credentials(key)
        except exceptions.AuthenticationFailed:
            # If that fails, try without the "Token " prefix
            # This handles cases where Swagger sends just the token
            if key.startswith('Token '):
                # Remove the Token prefix and try again
                clean_key = key[6:]  # Remove "Token "
                try:
                    return super().authenticate_credentials(clean_key)
                except exceptions.AuthenticationFailed:
                    pass
            else:
                # Key doesn't start with "Token ", try it directly
                try:
                    return super().authenticate_credentials(key)
                except exceptions.AuthenticationFailed:
                    pass

        # If all attempts fail, raise the original error
        raise exceptions.AuthenticationFailed('Invalid token.')
