from django.shortcuts import render ,HttpResponse,redirect
from Medicose.models import Detail,records,doctor,profile
from django.core.files.storage import FileSystemStorage
from Medicose.forms import recordform,DoctorForm,ProfileForm
from django.contrib import messages
from django.conf import settings
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login , logout
from datetime import datetime
import openai
import json


openai.api_key = settings.OPENAI_API_KEY


# Create your views here.
#keep your home page here
def index(request):
    return render (request,'index.html')


#keep your detail
@login_required(login_url="/login/")
def Detail_view(request):
    if request.method=="POST":
        name=request.POST.get("name")
        husband_name=request.POST.get("husband_name")
        phone=request.POST.get("phone")
        alt_phone=request.POST.get("alt_phone")
        email=request.POST.get("email")
        hospital=request.POST.get("hospital")
        medical_conditions=request.POST.get("medical_conditions")
        delivery_preference=request.POST.get("delivery_preference")
        allergies=request.POST.get("allergies")
        no_of_childs=request.POST.get("no_of_childs")
        height=request.POST.get("height")
        surgury=request.POST.get("surgury")
        age=request.POST.get("age")
        detail = Detail(
                name=name,
                husband_name=husband_name,
                email=email,
                phone=phone,
                alt_phone=alt_phone,
                preferred_hospital=hospital,
                medical_conditions=medical_conditions,
                allergies=allergies,
                delivery_preference=delivery_preference,
                surgury=surgury,
                height=height,
                no_of_childs=no_of_childs,
                age=age,
                created_at=datetime.today(),
                updated_at=datetime.today(),
            )
        detail.save()
        return render(request, 'Detail.html')
    return render (request,'Detail.html')

# def index(request):
#     return HttpResponse("<h1>Debug: Index Page Loaded</h1>") 


  

#keep your reords here
@login_required(login_url="/login/")
def records_view(request):
    if request.method == "POST":
        bloodGroup = request.POST.get("bloodGroup")
        lmp = request.POST.get("lmp")
        edd = request.POST.get("edd")

        # Sugar levels for three trimesters
        sugar1 = request.POST.get("sugar1")
        sugar2 = request.POST.get("sugar2")
        sugar3 = request.POST.get("sugar3")

        # Blood pressure levels
        bp1 = request.POST.get("bp1")
        bp2 = request.POST.get("bp2")
        bp3 = request.POST.get("bp3")

        # Hemoglobin levels
        hb1 = request.POST.get("hb1")
        hb2 = request.POST.get("hb2")
        hb3 = request.POST.get("hb3")

        # Weight tracking
        weight1 = request.POST.get("weight1")
        weight2 = request.POST.get("weight2")
        weight3 = request.POST.get("weight3")

        # TFT levels
        tft1 = request.POST.get("tft1")
        tft2 = request.POST.get("tft2")
        tft3 = request.POST.get("tft3")

        # Vaccines
        tt_vaccine = request.POST.get("tt_vaccine")=="on"
        influenza_vaccine = request.POST.get("influenza_vaccine")=="on"
        tdap_vaccine = request.POST.get("tdap_vaccine")=="on"

        # Uterus examinations (file uploads)

        # Infections
        infection = request.POST.get("infection")

        # Handling file uploads (PDFs, images)
        fs = FileSystemStorage()

        # Save files if they exist
        utr1 = request.FILES.get("utr1")
        utr2 = request.FILES.get("utr2")
        utr3 = request.FILES.get("utr3")

        sonography1 = request.FILES.get("sonography1")
        sonography2 = request.FILES.get("sonography2")
        sonography3 = request.FILES.get("sonography3")
        sonography4 = request.FILES.get("sonography4")

        # Save the data in the database
        records.objects.create(
            bloodGroup=bloodGroup,
            lmp=lmp,
            edd=edd,
            sugar1=sugar1, sugar2=sugar2, sugar3=sugar3,
            bp1=bp1, bp2=bp2, bp3=bp3,
            hb1=hb1, hb2=hb2, hb3=hb3,
            weight1=weight1, weight2=weight2, weight3=weight3,
            tft1=tft1, tft2=tft2, tft3=tft3,
            tt_vaccine=tt_vaccine,
            influenza_vaccine=influenza_vaccine,
            tdap_vaccine=tdap_vaccine,
            utr1=utr1, utr2=utr2, utr3=utr3,
            sonography1=sonography1, sonography2=sonography2, 
            sonography3=sonography3, sonography4=sonography4,
            infection=infection
        )
       
    if request.method == "POST":
        form = recordform(request.POST) 
        
        if form.is_valid():
            form.save()  # ✅ Save form data
            messages.success(request, "Record added successfully!")  # 🔔 Success notification
            return redirect('records')  # Redirect to clear the form
            
        else:
            messages.error(request, "Please correct the errors below.")  # ❌ Error notification

    else:
        form = recordform() 
        # return render(request, "records.html", {"form": form})  # Instantiate a blank form

    return render(request, "records.html")




#keep your doctors
@login_required(login_url="/login/")
def doctor_view(request):
    doctors = doctor.objects.all()
    return render(request, "doctor.html", {"doctors": doctors})

#adding doctor
def add_doctor(request):
    if request.method == "POST":
        form = DoctorForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('doctor_view')
    else:
        form = DoctorForm()
    return render(request, 'add_doctor.html', {'form': form})




#keep your about detail here
def about_view(request):
    return render(request, "about.html")



#your detail of chatbox and ai 
def chat_view(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        user_message = data.get('message', '')

        try:
            response = openai.chat.completions.create(
                model="gpt-3.5-turbo",  # or "gpt-4" or "gpt-4o"
                messages=[{"role": "user", "content": user_message}]
            )

            reply = response.choices[0].message.content
            return JsonResponse({'reply': reply})

        except Exception as e:
            return JsonResponse({'reply': f"Error: {str(e)}"}, status=500)

    return JsonResponse({'error': 'Method not allowed'}, status=405)



def services(request):
    return HttpResponse ('this is services page')
def contact(request):
    return render(request, "contact.html")

def register_view(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request,user)
            return redirect("/")
    else:
        data = {"username":"","password1":"","password2":""}
        

        form = UserCreationForm(initial=data)
    
    return render(request, "register.html" ,{'form':form})
      

def login_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            
            login(request,user)
            # messages.success(request,"Congratuations!! You are succesfully logged in ")
            return redirect("/")
            
    else:
        data = {"username":"","password":""}
        form = AuthenticationForm(initial=data)
       
    
    return render(request, "login.html" ,{'form':form})

def logout_view(request):
    logout(request)
    return render(request,"index.html")


@login_required
def profile_view(request):
    user = request.user

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        address = request.POST.get("address")
        language = request.POST.get("language")
        photo = request.FILES.get("photo")

        profile_data = {
            'phone': phone,
            'address': address,
            'language': language,
        }
        if photo:
            profile_data['photo'] = photo

        profile.objects.update_or_create(
            user=user,
            defaults=profile_data  # ✅ explicit key=value style here
        )

        return redirect('profile')

    # For GET request: fetch profile to prefill
    # user_profile, _ = profile.objects.get_or_create(last_name=last_name)

    return render(request, 'profile.html')


def guidence_view(request):
    
    return render(request,"guidence.html")

