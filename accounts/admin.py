from django.contrib import admin
from .models import User, InvitationToken, JoinRequest

admin.site.register(User)
admin.site.register(InvitationToken)
admin.site.register(JoinRequest)
