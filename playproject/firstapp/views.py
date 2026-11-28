from django.http import HttpResponse

# Create your view here.
def first(request):
    output = '''
    <html>
    <body bgcolor="cyan">
        <h2>My first play app project here</h2>
    </body>
    </html>
    '''

    response = HttpResponse(output)
    return response