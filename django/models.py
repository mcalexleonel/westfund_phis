# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class A1Phi(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    datecreated = models.DateTimeField(db_column='DateCreated', blank=True, null=True)  # Field name made lowercase.
    medicarelevysurchargeexempt = models.BooleanField(db_column='MedicareLevySurchargeExempt', blank=True, null=True)  # Field name made lowercase.
    fundcode = models.TextField(db_column='FundCode', blank=True, null=True)  # Field name made lowercase.
    productgroupcode = models.TextField(db_column='ProductGroupCode', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    producturl = models.TextField(db_column='ProductURL', blank=True, null=True)  # Field name made lowercase.
    dateapproved = models.DateTimeField(db_column='DateApproved', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    producttype = models.TextField(db_column='ProductType', blank=True, null=True)  # Field name made lowercase.
    premiumhospitalcomponent = models.FloatField(db_column='PremiumHospitalComponent', blank=True, null=True)  # Field name made lowercase.
    statusdate = models.DateTimeField(db_column='StatusDate', blank=True, null=True)  # Field name made lowercase.
    productid = models.TextField(db_column='ProductID', blank=True, null=True)  # Field name made lowercase.
    fundsproductcode = models.TextField(db_column='FundsProductCode', blank=True, null=True)  # Field name made lowercase.
    productcode = models.TextField(db_column='ProductCode', blank=True, null=True)  # Field name made lowercase.
    productstatus = models.TextField(db_column='ProductStatus', blank=True, null=True)  # Field name made lowercase.
    datevalidfrom = models.DateTimeField(db_column='DateValidFrom', blank=True, null=True)  # Field name made lowercase.
    datevalidto = models.DateTimeField(db_column='DateValidTo', blank=True, null=True)  # Field name made lowercase.
    publishdate = models.DateTimeField(db_column='PublishDate', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    datemodified = models.DateTimeField(db_column='DateModified', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', blank=True, null=True)  # Field name made lowercase.
    dateissued = models.DateTimeField(db_column='DateIssued', blank=True, null=True)  # Field name made lowercase.
    premiumnorebate = models.FloatField(db_column='PremiumNoRebate', blank=True, null=True)  # Field name made lowercase.
    iscorporate = models.BooleanField(db_column='IsCorporate', blank=True, null=True)  # Field name made lowercase.
    corporatetext = models.TextField(db_column='CorporateText', blank=True, null=True)  # Field name made lowercase.
    availablewith = models.TextField(db_column='AvailableWith', blank=True, null=True)  # Field name made lowercase.
    brandcode = models.TextField(db_column='BrandCode', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'A1_PHI'


class B1Whoiscovered(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    onlyoneperson = models.BooleanField(db_column='OnlyOnePerson', blank=True, null=True)  # Field name made lowercase.
    numberofadults = models.IntegerField(db_column='NumberOfAdults', blank=True, null=True)  # Field name made lowercase.
    child = models.BooleanField(db_column='Child', blank=True, null=True)  # Field name made lowercase.
    conditionalnonstudent = models.BooleanField(db_column='ConditionalNonStudent', blank=True, null=True)  # Field name made lowercase.
    disability = models.BooleanField(db_column='Disability', blank=True, null=True)  # Field name made lowercase.
    nonclassified = models.BooleanField(db_column='NonClassified', blank=True, null=True)  # Field name made lowercase.
    nonstudent = models.BooleanField(db_column='NonStudent', blank=True, null=True)  # Field name made lowercase.
    student = models.BooleanField(db_column='Student', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'B1_WhoIsCovered'


class B2Covertype(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    single = models.BooleanField(db_column='Single', blank=True, null=True)  # Field name made lowercase.
    couple = models.BooleanField(db_column='Couple', blank=True, null=True)  # Field name made lowercase.
    family = models.BooleanField(db_column='Family', blank=True, null=True)  # Field name made lowercase.
    singleparentfamily = models.BooleanField(db_column='SingleParentFamily', blank=True, null=True)  # Field name made lowercase.
    childrenonly = models.BooleanField(db_column='ChildrenOnly', blank=True, null=True)  # Field name made lowercase.
    extendedfamily = models.BooleanField(db_column='ExtendedFamily', blank=True, null=True)  # Field name made lowercase.
    singleanydependants = models.BooleanField(db_column='SingleAnyDependants', blank=True, null=True)  # Field name made lowercase.
    coupleanydependants = models.BooleanField(db_column='CoupleAnyDependants', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'B2_CoverType'


class C1Excesses(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    excessperadmission = models.FloatField(db_column='ExcessPerAdmission', blank=True, null=True)  # Field name made lowercase.
    excessperpolicy = models.FloatField(db_column='ExcessPerPolicy', blank=True, null=True)  # Field name made lowercase.
    excessperperson = models.FloatField(db_column='ExcessPerPerson', blank=True, null=True)  # Field name made lowercase.
    excesstype = models.TextField(db_column='ExcessType', blank=True, null=True)  # Field name made lowercase.
    dependents = models.TextField(db_column='Dependents', blank=True, null=True)  # Field name made lowercase.
    accidents = models.TextField(db_column='Accidents', blank=True, null=True)  # Field name made lowercase.
    daysurgery = models.TextField(db_column='DaySurgery', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'C1_Excesses'


class D1Copayments(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    privatemax = models.FloatField(db_column='PrivateMax', blank=True, null=True)  # Field name made lowercase.
    annualmax = models.FloatField(db_column='AnnualMax', blank=True, null=True)  # Field name made lowercase.
    daysurgery = models.IntegerField(db_column='DaySurgery', blank=True, null=True)  # Field name made lowercase.
    sharedmax = models.FloatField(db_column='SharedMax', blank=True, null=True)  # Field name made lowercase.
    copaymenttype = models.TextField(db_column='CoPaymentType', blank=True, null=True)  # Field name made lowercase.
    private = models.IntegerField(db_column='Private', blank=True, null=True)  # Field name made lowercase.
    shared = models.IntegerField(db_column='Shared', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'D1_CoPayments'


class E1Addons(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    amp = models.TextField(db_column='AMP', blank=True, null=True)  # Field name made lowercase.
    gs3 = models.TextField(db_column='GS3', blank=True, null=True)  # Field name made lowercase.
    gs1 = models.TextField(db_column='GS1', blank=True, null=True)  # Field name made lowercase.
    gs5 = models.TextField(db_column='GS5', blank=True, null=True)  # Field name made lowercase.
    gs4 = models.TextField(db_column='GS4', blank=True, null=True)  # Field name made lowercase.
    gs2 = models.TextField(db_column='GS2', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'E1_AddOns'


class F1Hospitalcover(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    otherproductfeatures = models.TextField(db_column='OtherProductFeatures', blank=True, null=True)  # Field name made lowercase.
    hospitalpercent = models.TextField(db_column='HospitalPercent', blank=True, null=True)  # Field name made lowercase.
    limithospitaldays = models.BigIntegerField(db_column='LimitHospitalDays', blank=True, null=True)  # Field name made lowercase.
    accommodationtext = models.TextField(db_column='AccommodationText', blank=True, null=True)  # Field name made lowercase.
    hospitaltier = models.TextField(db_column='HospitalTier', blank=True, null=True)  # Field name made lowercase.
    traveloraccommodationbenefits = models.BooleanField(db_column='TravelOrAccommodationBenefits', blank=True, null=True)  # Field name made lowercase.
    accommodation = models.TextField(db_column='Accommodation', blank=True, null=True)  # Field name made lowercase.
    accidentcover = models.BooleanField(db_column='AccidentCover', blank=True, null=True)  # Field name made lowercase.
    agebaseddiscount = models.BooleanField(db_column='AgeBasedDiscount', blank=True, null=True)  # Field name made lowercase.
    agebaseddiscountfortransferee = models.BooleanField(db_column='AgeBasedDiscountForTransferee', blank=True, null=True)  # Field name made lowercase.
    knowngapcover = models.BooleanField(db_column='KnownGapCover', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'F1_HospitalCover'


class F2Medicalservices(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    assistedreproductive = models.TextField(db_column='AssistedReproductive', blank=True, null=True)  # Field name made lowercase.
    painmanagementwithdevice = models.TextField(db_column='PainManagementWithDevice', blank=True, null=True)  # Field name made lowercase.
    jointreconstructions = models.TextField(db_column='JointReconstructions', blank=True, null=True)  # Field name made lowercase.
    jointreplacements = models.TextField(db_column='JointReplacements', blank=True, null=True)  # Field name made lowercase.
    kidneybladder = models.TextField(db_column='KidneyBladder', blank=True, null=True)  # Field name made lowercase.
    lungchest = models.TextField(db_column='LungChest', blank=True, null=True)  # Field name made lowercase.
    malereproductive = models.TextField(db_column='MaleReproductive', blank=True, null=True)  # Field name made lowercase.
    miscarriageterminationofpregnancy = models.TextField(db_column='MiscarriageTerminationOfPregnancy', blank=True, null=True)  # Field name made lowercase.
    painmanagement = models.TextField(db_column='PainManagement', blank=True, null=True)  # Field name made lowercase.
    palliativecare = models.TextField(db_column='PalliativeCare', blank=True, null=True)  # Field name made lowercase.
    backneckspine = models.TextField(db_column='BackNeckSpine', blank=True, null=True)  # Field name made lowercase.
    plasticreconstructivesurgery = models.TextField(db_column='PlasticReconstructiveSurgery', blank=True, null=True)  # Field name made lowercase.
    podiatricsurgery = models.TextField(db_column='PodiatricSurgery', blank=True, null=True)  # Field name made lowercase.
    pregnancybirth = models.TextField(db_column='PregnancyBirth', blank=True, null=True)  # Field name made lowercase.
    rehabilitation = models.TextField(db_column='Rehabilitation', blank=True, null=True)  # Field name made lowercase.
    skin = models.TextField(db_column='Skin', blank=True, null=True)  # Field name made lowercase.
    sleepstudies = models.TextField(db_column='SleepStudies', blank=True, null=True)  # Field name made lowercase.
    tonsilsadenoidsgrommets = models.TextField(db_column='TonsilsAdenoidsGrommets', blank=True, null=True)  # Field name made lowercase.
    insulinpumps = models.TextField(db_column='InsulinPumps', blank=True, null=True)  # Field name made lowercase.
    implantationhearingdevices = models.TextField(db_column='ImplantationHearingDevices', blank=True, null=True)  # Field name made lowercase.
    hospitalpsychiatric = models.TextField(db_column='HospitalPsychiatric', blank=True, null=True)  # Field name made lowercase.
    herniaappendix = models.TextField(db_column='HerniaAppendix', blank=True, null=True)  # Field name made lowercase.
    blood = models.TextField(db_column='Blood', blank=True, null=True)  # Field name made lowercase.
    bonejointmuscle = models.TextField(db_column='BoneJointMuscle', blank=True, null=True)  # Field name made lowercase.
    brainnervoussystem = models.TextField(db_column='BrainNervousSystem', blank=True, null=True)  # Field name made lowercase.
    breastsurgery = models.TextField(db_column='BreastSurgery', blank=True, null=True)  # Field name made lowercase.
    cataracts = models.TextField(db_column='Cataracts', blank=True, null=True)  # Field name made lowercase.
    chemotherapyradiotherapyimmunotherapy = models.TextField(db_column='ChemotherapyRadiotherapyImmunotherapy', blank=True, null=True)  # Field name made lowercase.
    dentalsurgery = models.TextField(db_column='DentalSurgery', blank=True, null=True)  # Field name made lowercase.
    diabetes = models.TextField(db_column='Diabetes', blank=True, null=True)  # Field name made lowercase.
    dialysis = models.TextField(db_column='Dialysis', blank=True, null=True)  # Field name made lowercase.
    digestivesystem = models.TextField(db_column='DigestiveSystem', blank=True, null=True)  # Field name made lowercase.
    earnosethroat = models.TextField(db_column='EarNoseThroat', blank=True, null=True)  # Field name made lowercase.
    eye = models.TextField(db_column='Eye', blank=True, null=True)  # Field name made lowercase.
    gastrointestinalendoscopy = models.TextField(db_column='GastrointestinalEndoscopy', blank=True, null=True)  # Field name made lowercase.
    gynaecology = models.TextField(db_column='Gynaecology', blank=True, null=True)  # Field name made lowercase.
    heartvascular = models.TextField(db_column='HeartVascular', blank=True, null=True)  # Field name made lowercase.
    weightlosssurgery = models.TextField(db_column='WeightLossSurgery', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'F2_MedicalServices'


class F3Waitingperiods(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    subacute = models.TextField(db_column='SubAcute', blank=True, null=True)  # Field name made lowercase.
    preexisting = models.TextField(db_column='PreExisting', blank=True, null=True)  # Field name made lowercase.
    other = models.TextField(db_column='Other', blank=True, null=True)  # Field name made lowercase.
    pregnancybirth = models.TextField(db_column='PregnancyBirth', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'F3_WaitingPeriods'


class FundAddress3A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    postcode = models.TextField(db_column='Postcode', blank=True, null=True)  # Field name made lowercase.
    town = models.TextField(db_column='Town', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    addressline1 = models.TextField(db_column='AddressLine1', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Address_3A'


class FundAgreementhospitals10A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    agreementhospitalslist = models.TextField(db_column='AgreementHospitalsList', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_AgreementHospitals_10A'


class FundAgreementhospitals10C(models.Model):
    fund_agreementhospitals_10c_id = models.TextField(db_column='Fund_AgreementHospitals_10C_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    number_0 = models.TextField(db_column='0', blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.

    class Meta:
        managed = False
        db_table = 'Fund_AgreementHospitals_10C'


class FundAmbulance11A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    calloutfees = models.BooleanField(db_column='CallOutFees', blank=True, null=True)  # Field name made lowercase.
    cover = models.TextField(db_column='Cover', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11A'


class FundAmbulance11B(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    unit = models.TextField(db_column='Unit', blank=True, null=True)  # Field name made lowercase.
    field_field = models.BigIntegerField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11B'


class FundAmbulance11C(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    field_field = models.BigIntegerField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.
    unit = models.TextField(db_column='Unit', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11C'


class FundAmbulance11D(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    noambulancelimit = models.BooleanField(db_column='NoAmbulanceLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11D'


class FundAmbulance11E(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.BigIntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.BigIntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11E'


class FundAmbulance11G(models.Model):
    fund_ambulance_11g_id = models.TextField(db_column='Fund_Ambulance_11G_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    field_field = models.TextField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11G'


class FundAmbulance11H(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    unit = models.TextField(db_column='Unit', blank=True, null=True)  # Field name made lowercase.
    field_field = models.BigIntegerField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11H'


class FundAmbulance11I(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    noambulancelimit = models.BooleanField(db_column='NoAmbulanceLimit', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Ambulance_11I'


class FundFunddependants12A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    nonclassifieddependantdescription = models.TextField(db_column='NonClassifiedDependantDescription', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_FundDependants_12A'


class FundFunddependants12C(models.Model):
    fund_funddependants_12c_id = models.TextField(db_column='Fund_FundDependants_12C_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    maxage = models.BigIntegerField(db_column='MaxAge', blank=True, null=True)  # Field name made lowercase.
    supported = models.BooleanField(db_column='Supported', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    minage = models.BigIntegerField(db_column='MinAge', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_FundDependants_12C'


class FundFundoptionalcoverage6B(models.Model):
    fund_fundoptionalcoverage_6b_id = models.TextField(db_column='Fund_FundOptionalCoverage_6B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    link = models.TextField(db_column='Link', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_FundOptionalCoverage_6B'


class FundFundpolicyoptions7B(models.Model):
    fund_fundpolicyoptions_7b_id = models.TextField(db_column='Fund_FundPolicyOptions_7B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    field_field = models.BooleanField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fund_FundPolicyOptions_7B'


class FundMain1A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    datecreated = models.DateTimeField(db_column='DateCreated', blank=True, null=True)  # Field name made lowercase.
    fundcode = models.TextField(db_column='FundCode', blank=True, null=True)  # Field name made lowercase.
    status = models.TextField(db_column='Status', blank=True, null=True)  # Field name made lowercase.
    website = models.TextField(db_column='Website', blank=True, null=True)  # Field name made lowercase.
    email = models.TextField(db_column='Email', blank=True, null=True)  # Field name made lowercase.
    dateapproved = models.DateTimeField(db_column='DateApproved', blank=True, null=True)  # Field name made lowercase.
    file_tag = models.TextField(blank=True, null=True)
    fundname = models.TextField(db_column='FundName', blank=True, null=True)  # Field name made lowercase.
    statusdate = models.DateTimeField(db_column='StatusDate', blank=True, null=True)  # Field name made lowercase.
    phone = models.TextField(db_column='Phone', blank=True, null=True)  # Field name made lowercase.
    fundid = models.TextField(db_column='FundID', blank=True, null=True)  # Field name made lowercase.
    corporatestructure = models.TextField(db_column='CorporateStructure', blank=True, null=True)  # Field name made lowercase.
    publishdate = models.DateTimeField(db_column='PublishDate', blank=True, null=True)  # Field name made lowercase.
    datemodified = models.DateTimeField(db_column='DateModified', blank=True, null=True)  # Field name made lowercase.
    fundtype = models.TextField(db_column='FundType', blank=True, null=True)  # Field name made lowercase.
    funddescription = models.TextField(db_column='FundDescription', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Main_1A'


class FundPreferredproviderservices9B(models.Model):
    fund_preferredproviderservices_9b_id = models.TextField(db_column='Fund_PreferredProviderServices_9B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    covered = models.TextField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    freetext = models.TextField(db_column='FreeText', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    manyalliedhealth = models.TextField(db_column='ManyAlliedHealth', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_PreferredProviderServices_9B'


class FundPreferredproviderservices9D(models.Model):
    fund_preferredproviderservices_9d_id = models.TextField(db_column='Fund_PreferredProviderServices_9D_ID', blank=True, null=True)  # Field name made lowercase.
    fund_preferredproviderservices_9b_id = models.TextField(db_column='Fund_PreferredProviderServices_9B_ID', blank=True, null=True)  # Field name made lowercase.
    number_0 = models.TextField(db_column='0', blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.

    class Meta:
        managed = False
        db_table = 'Fund_PreferredProviderServices_9D'


class FundRelatedbrandnames2B(models.Model):
    fund_relatedbrandnames_2b_id = models.TextField(db_column='Fund_RelatedBrandNames_2B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    usetobrandphis = models.BooleanField(db_column='UseToBrandPHIS', blank=True, null=True)  # Field name made lowercase.
    brandcode = models.TextField(db_column='BrandCode', blank=True, null=True)  # Field name made lowercase.
    brandphone = models.TextField(db_column='BrandPhone', blank=True, null=True)  # Field name made lowercase.
    brandwebsite = models.TextField(db_column='BrandWebsite', blank=True, null=True)  # Field name made lowercase.
    brandemail = models.TextField(db_column='BrandEmail', blank=True, null=True)  # Field name made lowercase.
    brandname = models.TextField(db_column='BrandName', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_RelatedBrandNames_2B'


class FundRelatedbrandnames2D(models.Model):
    fund_relatedbrandnames_2d_id = models.TextField(db_column='Fund_RelatedBrandNames_2D_ID', blank=True, null=True)  # Field name made lowercase.
    fund_relatedbrandnames_2b_id = models.TextField(db_column='Fund_RelatedBrandNames_2B_ID', blank=True, null=True)  # Field name made lowercase.
    field_field = models.TextField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_RelatedBrandNames_2D'


class FundRelationshipDb(models.Model):
    parent_table = models.TextField(blank=True, null=True)
    relationship = models.TextField(blank=True, null=True)
    child_table = models.TextField(blank=True, null=True)
    group_name = models.TextField(blank=True, null=True)
    primary_key = models.TextField(blank=True, null=True)
    foring_key = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Fund_Relationship_DB'


class FundRestrictions4A(models.Model):
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    restrictionparagraph = models.TextField(db_column='RestrictionParagraph', blank=True, null=True)  # Field name made lowercase.
    restrictionhint = models.TextField(db_column='RestrictionHint', blank=True, null=True)  # Field name made lowercase.
    restrictiondetails = models.TextField(db_column='RestrictionDetails', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'Fund_Restrictions_4A'


class FundStates8B(models.Model):
    fund_states_8b_id = models.TextField(db_column='Fund_States_8B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    number_0 = models.TextField(db_column='0', blank=True, null=True)  # Field renamed because it wasn't a valid Python identifier.

    class Meta:
        managed = False
        db_table = 'Fund_States_8B'


class FundTablecolumnsdescription(models.Model):
    table_name_code = models.TextField(blank=True, null=True)
    table_name = models.TextField(blank=True, null=True)
    column_name = models.TextField(blank=True, null=True)
    description = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Fund_TableColumnsDescription'


class FundTabledescription(models.Model):
    table_name_code = models.TextField(blank=True, null=True)
    table_name = models.TextField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'Fund_TableDescription'


class FundWebsitelinks5B(models.Model):
    fund_websitelinks_5b_id = models.TextField(db_column='Fund_WebsiteLinks_5B_ID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    field_field = models.TextField(db_column='$', blank=True, null=True)  # Field renamed to remove unsuitable characters. Field renamed because it started with '_'. Field renamed because it ended with '_'.

    class Meta:
        managed = False
        db_table = 'Fund_WebsiteLinks_5B'


class G10BenefitlimitsAcupuncture(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G10_BenefitLimits_Acupuncture'


class G10GeneralhealthservicesAcupuncture(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    acupuncturesubsequent = models.TextField(db_column='AcupunctureSubsequent', blank=True, null=True)  # Field name made lowercase.
    acupunctureinitial = models.TextField(db_column='AcupunctureInitial', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G10_GeneralHealthServices_Acupuncture'


class G10ServicecountlimitAcupuncture(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G10_ServiceCountLimit_Acupuncture'


class G10ServicescombinedAcupuncture(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G10_ServicesCombined_Acupuncture'


class G11BenefitlimitsHearingaids(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G11_BenefitLimits_HearingAids'


class G11GeneralhealthservicesHearingaids(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    hearingaid = models.TextField(db_column='HearingAid', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G11_GeneralHealthServices_HearingAids'


class G11ServicecountlimitHearingaids(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G11_ServiceCountLimit_HearingAids'


class G11ServicescombinedHearingaids(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G11_ServicesCombined_HearingAids'


class G12BenefitlimitsPsychology(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G12_BenefitLimits_Psychology'


class G12GeneralhealthservicesPsychology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    psychologyinitial = models.TextField(db_column='PsychologyInitial', blank=True, null=True)  # Field name made lowercase.
    psychologysubsequent = models.TextField(db_column='PsychologySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G12_GeneralHealthServices_Psychology'


class G12ServicecountlimitPsychology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G12_ServiceCountLimit_Psychology'


class G12ServicescombinedPsychology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G12_ServicesCombined_Psychology'


class G13BenefitlimitsOrthodontic(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G13_BenefitLimits_Orthodontic'


class G13GeneralhealthservicesOrthodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    orthodontic881bracesupperlowerplusretainer = models.TextField(db_column='Orthodontic881BracesUpperLowerPlusRetainer', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G13_GeneralHealthServices_Orthodontic'


class G13ServicecountlimitOrthodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G13_ServiceCountLimit_Orthodontic'


class G13ServicescombinedOrthodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    orthodontic = models.TextField(db_column='Orthodontic', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G13_ServicesCombined_Orthodontic'


class G14BenefitlimitsGlucosemonitor(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G14_BenefitLimits_GlucoseMonitor'


class G14GeneralhealthservicesGlucosemonitor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    bloodglucosemonitor = models.TextField(db_column='BloodGlucoseMonitor', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G14_GeneralHealthServices_GlucoseMonitor'


class G14ServicecountlimitGlucosemonitor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G14_ServiceCountLimit_GlucoseMonitor'


class G14ServicescombinedGlucosemonitor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G14_ServicesCombined_GlucoseMonitor'


class G15BenefitlimitsDietetics(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G15_BenefitLimits_Dietetics'


class G15GeneralhealthservicesDietetics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    dieteticsinitial = models.TextField(db_column='DieteticsInitial', blank=True, null=True)  # Field name made lowercase.
    dieteticssubsequent = models.TextField(db_column='DieteticsSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G15_GeneralHealthServices_Dietetics'


class G15ServicecountlimitDietetics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G15_ServiceCountLimit_Dietetics'


class G15ServicescombinedDietetics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G15_ServicesCombined_Dietetics'


class G16BenefitlimitsHomenursing(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G16_BenefitLimits_HomeNursing'


class G16GeneralhealthservicesHomenursing(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    homenursinginitial = models.TextField(db_column='HomeNursingInitial', blank=True, null=True)  # Field name made lowercase.
    homenursingsubsequent = models.TextField(db_column='HomeNursingSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G16_GeneralHealthServices_HomeNursing'


class G16ServicecountlimitHomenursing(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G16_ServiceCountLimit_HomeNursing'


class G16ServicescombinedHomenursing(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.TextField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G16_ServicesCombined_HomeNursing'


class G17BenefitlimitsOrthotics(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G17_BenefitLimits_Orthotics'


class G17GeneralhealthservicesOrthotics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G17_GeneralHealthServices_Orthotics'


class G17ServicecountlimitOrthotics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G17_ServiceCountLimit_Orthotics'


class G17ServicescombinedOrthotics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G17_ServicesCombined_Orthotics'


class G18BenefitlimitsAntenatalpostnatal(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G18_BenefitLimits_AntenatalPostnatal'


class G18GeneralhealthservicesAntenatalpostnatal(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatalinitial = models.TextField(db_column='AntenatalPostnatalInitial', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatalsubsequent = models.TextField(db_column='AntenatalPostnatalSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G18_GeneralHealthServices_AntenatalPostnatal'


class G18ServicecountlimitAntenatalpostnatal(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G18_ServiceCountLimit_AntenatalPostnatal'


class G18ServicescombinedAntenatalpostnatal(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.TextField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G18_ServicesCombined_AntenatalPostnatal'


class G19BenefitlimitsOrthoptics(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G19_BenefitLimits_Orthoptics'


class G19GeneralhealthservicesOrthoptics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    orthopticsinitial = models.TextField(db_column='OrthopticsInitial', blank=True, null=True)  # Field name made lowercase.
    orthopticssubsequent = models.TextField(db_column='OrthopticsSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G19_GeneralHealthServices_Orthoptics'


class G19ServicecountlimitOrthoptics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G19_ServiceCountLimit_Orthoptics'


class G19ServicescombinedOrthoptics(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G19_ServicesCombined_Orthoptics'


class G1Generalhealthcover(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    specialfeatures = models.TextField(db_column='SpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    otherproductfeatures = models.TextField(db_column='OtherProductFeatures', blank=True, null=True)  # Field name made lowercase.
    allstateshavesamebenefits = models.BooleanField(db_column='AllStatesHaveSameBenefits', blank=True, null=True)  # Field name made lowercase.
    optionalservicesproduct = models.TextField(db_column='OptionalServicesProduct', blank=True, null=True)  # Field name made lowercase.
    otherservices = models.TextField(db_column='OtherServices', blank=True, null=True)  # Field name made lowercase.
    maxservicescovered = models.BigIntegerField(db_column='MaxServicesCovered', blank=True, null=True)  # Field name made lowercase.
    nolimitonpreventativedental = models.BooleanField(db_column='NoLimitOnPreventativeDental', blank=True, null=True)  # Field name made lowercase.
    productpreferredproviderservices = models.BooleanField(db_column='ProductPreferredProviderServices', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G1_GeneralHealthCover'


class G20BenefitlimitsSpeechtherapy(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G20_BenefitLimits_SpeechTherapy'


class G20GeneralhealthservicesSpeechtherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    speechtherapyinitial = models.TextField(db_column='SpeechTherapyInitial', blank=True, null=True)  # Field name made lowercase.
    speechtherapysubsequent = models.TextField(db_column='SpeechTherapySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G20_GeneralHealthServices_SpeechTherapy'


class G20ServicecountlimitSpeechtherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G20_ServiceCountLimit_SpeechTherapy'


class G20ServicescombinedSpeechtherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G20_ServicesCombined_SpeechTherapy'


class G21BenefitlimitsRemedialmassage(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G21_BenefitLimits_RemedialMassage'


class G21GeneralhealthservicesRemedialmassage(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    remedialmassageinitial = models.TextField(db_column='RemedialMassageInitial', blank=True, null=True)  # Field name made lowercase.
    remedialmassagesubsequent = models.TextField(db_column='RemedialMassageSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G21_GeneralHealthServices_RemedialMassage'


class G21ServicecountlimitRemedialmassage(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G21_ServiceCountLimit_RemedialMassage'


class G21ServicescombinedRemedialmassage(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G21_ServicesCombined_RemedialMassage'


class G22BenefitlimitsAudiology(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G22_BenefitLimits_Audiology'


class G22GeneralhealthservicesAudiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    audiologyinitial = models.TextField(db_column='AudiologyInitial', blank=True, null=True)  # Field name made lowercase.
    audiologysubsequent = models.TextField(db_column='AudiologySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G22_GeneralHealthServices_Audiology'


class G22ServicecountlimitAudiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G22_ServiceCountLimit_Audiology'


class G22ServicescombinedAudiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.TextField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G22_ServicesCombined_Audiology'


class G23BenefitlimitsOccupationaltherapy(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G23_BenefitLimits_OccupationalTherapy'


class G23GeneralhealthservicesOccupationaltherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapyinitial = models.TextField(db_column='OccupationalTherapyInitial', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapysubsequent = models.TextField(db_column='OccupationalTherapySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G23_GeneralHealthServices_OccupationalTherapy'


class G23ServicecountlimitOccupationaltherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G23_ServiceCountLimit_OccupationalTherapy'


class G23ServicescombinedOccupationaltherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G23_ServicesCombined_OccupationalTherapy'


class G24BenefitlimitsVaccinations(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G24_BenefitLimits_Vaccinations'


class G24GeneralhealthservicesVaccinations(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    vaccinationsservice = models.TextField(db_column='VaccinationsService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G24_GeneralHealthServices_Vaccinations'


class G24ServicecountlimitVaccinations(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G24_ServiceCountLimit_Vaccinations'


class G24ServicescombinedVaccinations(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G24_ServicesCombined_Vaccinations'


class G25BenefitlimitsEndodontic(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G25_BenefitLimits_Endodontic'


class G25GeneralhealthservicesEndodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    endodontic417rootcanaltherapy = models.TextField(db_column='Endodontic417RootCanalTherapy', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G25_GeneralHealthServices_Endodontic'


class G25ServicecountlimitEndodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G25_ServiceCountLimit_Endodontic'


class G25ServicescombinedEndodontic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    endodontic = models.TextField(db_column='Endodontic', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G25_ServicesCombined_Endodontic'


class G26BenefitlimitsExercisephysiology(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G26_BenefitLimits_ExercisePhysiology'


class G26GeneralhealthservicesExercisephysiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    exercisephysiologyinitial = models.TextField(db_column='ExercisePhysiologyInitial', blank=True, null=True)  # Field name made lowercase.
    exercisephysiologysubsequent = models.TextField(db_column='ExercisePhysiologySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G26_GeneralHealthServices_ExercisePhysiology'


class G26ServicecountlimitExercisephysiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G26_ServiceCountLimit_ExercisePhysiology'


class G26ServicescombinedExercisephysiology(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G26_ServicesCombined_ExercisePhysiology'


class G27BenefitlimitsOsteopathy(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G27_BenefitLimits_Osteopathy'


class G27GeneralhealthservicesOsteopathy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    osteopathyinitial = models.TextField(db_column='OsteopathyInitial', blank=True, null=True)  # Field name made lowercase.
    osteopathysubsequent = models.TextField(db_column='OsteopathySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G27_GeneralHealthServices_Osteopathy'


class G27ServicecountlimitOsteopathy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G27_ServiceCountLimit_Osteopathy'


class G27ServicescombinedOsteopathy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G27_ServicesCombined_Osteopathy'


class G28BenefitlimitsChineseherbalmedicine(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G28_BenefitLimits_ChineseHerbalMedicine'


class G28GeneralhealthservicesChineseherbalmedicine(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicineinitial = models.TextField(db_column='ChineseHerbalMedicineInitial', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicinesubsequent = models.TextField(db_column='ChineseHerbalMedicineSubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G28_GeneralHealthServices_ChineseHerbalMedicine'


class G28ServicecountlimitChineseherbalmedicine(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G28_ServiceCountLimit_ChineseHerbalMedicine'


class G28ServicescombinedChineseherbalmedicine(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G28_ServicesCombined_ChineseHerbalMedicine'


class G29BenefitlimitsNonpbs(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G29_BenefitLimits_NonPBS'


class G29GeneralhealthservicesNonpbs(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    nonpbsprescription = models.TextField(db_column='NonPBSPrescription', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G29_GeneralHealthServices_NonPBS'


class G29ServicecountlimitNonpbs(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G29_ServiceCountLimit_NonPBS'


class G29ServicescombinedNonpbs(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    nonpbs = models.TextField(db_column='NonPBS', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.TextField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.TextField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.TextField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G29_ServicesCombined_NonPBS'


class G2Productpreferred(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    freetext = models.TextField(db_column='FreeText', blank=True, null=True)  # Field name made lowercase.
    dental = models.FloatField(db_column='Dental', blank=True, null=True)  # Field name made lowercase.
    optical = models.FloatField(db_column='Optical', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G2_ProductPreferred'


class G3BenefitlimitsDentalgeneral(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G3_BenefitLimits_DentalGeneral'


class G3GeneralhealthservicesDentalgeneral(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral012periodicexam = models.TextField(db_column='DentalGeneral012PeriodicExam', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral114scaleclean = models.TextField(db_column='DentalGeneral114ScaleClean', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral121fluoride = models.TextField(db_column='DentalGeneral121Fluoride', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral322extraction = models.TextField(db_column='DentalGeneral322Extraction', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G3_GeneralHealthServices_DentalGeneral'


class G3ServicecountlimitDentalgeneral(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G3_ServiceCountLimit_DentalGeneral'


class G3ServicescombinedDentalgeneral(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral = models.TextField(db_column='DentalGeneral', blank=True, null=True)  # Field name made lowercase.
    endodontic = models.TextField(db_column='Endodontic', blank=True, null=True)  # Field name made lowercase.
    dentalmajor = models.TextField(db_column='DentalMajor', blank=True, null=True)  # Field name made lowercase.
    orthodontic = models.TextField(db_column='Orthodontic', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.TextField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    nonpbs = models.TextField(db_column='NonPBS', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    optical = models.TextField(db_column='Optical', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.TextField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G3_ServicesCombined_DentalGeneral'


class G4BenefitlimitsDentalmajor(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G4_BenefitLimits_DentalMajor'


class G4GeneralhealthservicesDentalmajor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    dentalmajor615fullcrownveneered = models.TextField(db_column='DentalMajor615FullCrownVeneered', blank=True, null=True)  # Field name made lowercase.
    dentalmajor322extraction = models.TextField(db_column='DentalMajor322Extraction', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G4_GeneralHealthServices_DentalMajor'


class G4ServicecountlimitDentalmajor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G4_ServiceCountLimit_DentalMajor'


class G4ServicescombinedDentalmajor(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    dentalmajor = models.TextField(db_column='DentalMajor', blank=True, null=True)  # Field name made lowercase.
    endodontic = models.TextField(db_column='Endodontic', blank=True, null=True)  # Field name made lowercase.
    orthodontic = models.TextField(db_column='Orthodontic', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.TextField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    optical = models.TextField(db_column='Optical', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    nonpbs = models.TextField(db_column='NonPBS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G4_ServicesCombined_DentalMajor'


class G5BenefitlimitsOptical(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G5_BenefitLimits_Optical'


class G5GeneralhealthservicesOptical(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    opticalsinglevisionlenses = models.TextField(db_column='OpticalSingleVisionLenses', blank=True, null=True)  # Field name made lowercase.
    opticalmultifocallenses = models.TextField(db_column='OpticalMultiFocalLenses', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G5_GeneralHealthServices_Optical'


class G5ServicecountlimitOptical(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G5_ServiceCountLimit_Optical'


class G5ServicescombinedOptical(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    optical = models.TextField(db_column='Optical', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.TextField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    nonpbs = models.TextField(db_column='NonPBS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G5_ServicesCombined_Optical'


class G6BenefitlimitsPhysiotherapy(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G6_BenefitLimits_Physiotherapy'


class G6GeneralhealthservicesPhysiotherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    physiotherapyinitial = models.TextField(db_column='PhysiotherapyInitial', blank=True, null=True)  # Field name made lowercase.
    physiotherapysubsequent = models.TextField(db_column='PhysiotherapySubsequent', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G6_GeneralHealthServices_Physiotherapy'


class G6ServicecountlimitPhysiotherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G6_ServiceCountLimit_Physiotherapy'


class G6ServicescombinedPhysiotherapy(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.TextField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.TextField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.TextField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.TextField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G6_ServicesCombined_Physiotherapy'


class G7BenefitlimitsChiropractic(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G7_BenefitLimits_Chiropractic'


class G7GeneralhealthservicesChiropractic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    chiropracticsubsequent = models.TextField(db_column='ChiropracticSubsequent', blank=True, null=True)  # Field name made lowercase.
    chiropracticinitial = models.TextField(db_column='ChiropracticInitial', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G7_GeneralHealthServices_Chiropractic'


class G7ServicecountlimitChiropractic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G7_ServiceCountLimit_Chiropractic'


class G7ServicescombinedChiropractic(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.TextField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.TextField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G7_ServicesCombined_Chiropractic'


class G8BenefitlimitsHealthmanagement(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G8_BenefitLimits_HealthManagement'


class G8GeneralhealthservicesHealthmanagement(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G8_GeneralHealthServices_HealthManagement'


class G8ServicecountlimitHealthmanagement(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G8_ServiceCountLimit_HealthManagement'


class G8ServicescombinedHealthmanagement(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.TextField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G8_ServicesCombined_HealthManagement'


class G9BenefitlimitsPodiatry(models.Model):
    phi_generalhealthcover_10m_id = models.TextField(db_column='PHI_GeneralHealthCover_10M_ID', blank=True, null=True)  # Field name made lowercase.
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    freetextlimit = models.TextField(db_column='FreeTextLimit', blank=True, null=True)  # Field name made lowercase.
    lifetimelimit = models.FloatField(db_column='LifetimeLimit', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    annuallimit = models.FloatField(db_column='AnnualLimit', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    limitperservice = models.FloatField(db_column='LimitPerService', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G9_BenefitLimits_Podiatry'


class G9GeneralhealthservicesPodiatry(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    title = models.TextField(db_column='Title', blank=True, null=True)  # Field name made lowercase.
    covered = models.BooleanField(db_column='Covered', blank=True, null=True)  # Field name made lowercase.
    hasspecialfeatures = models.BooleanField(db_column='HasSpecialFeatures', blank=True, null=True)  # Field name made lowercase.
    waitingperiod = models.TextField(db_column='WaitingPeriod', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    podiatrysubsequent = models.TextField(db_column='PodiatrySubsequent', blank=True, null=True)  # Field name made lowercase.
    podiatryinitial = models.TextField(db_column='PodiatryInitial', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G9_GeneralHealthServices_Podiatry'


class G9ServicecountlimitPodiatry(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    servicecountyears = models.IntegerField(db_column='ServiceCountYears', blank=True, null=True)  # Field name made lowercase.
    servicelimittype = models.TextField(db_column='ServiceLimitType', blank=True, null=True)  # Field name made lowercase.
    servicecount = models.IntegerField(db_column='ServiceCount', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G9_ServiceCountLimit_Podiatry'


class G9ServicescombinedPodiatry(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    includesotherunlisted = models.BooleanField(db_column='IncludesOtherUnlisted', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.TextField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.TextField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.TextField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.TextField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.TextField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.TextField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.TextField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    psychology = models.TextField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.TextField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.TextField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.TextField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.TextField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.TextField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.TextField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.
    audiology = models.TextField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.TextField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'G9_ServicesCombined_Podiatry'


class H1AmbulanceWaitingperiod(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    calloutfees = models.BooleanField(db_column='CallOutFees', blank=True, null=True)  # Field name made lowercase.
    cover = models.TextField(db_column='Cover', blank=True, null=True)  # Field name made lowercase.
    waitingperiodemergency = models.TextField(db_column='WaitingPeriodEmergency', blank=True, null=True)  # Field name made lowercase.
    waitingperiodnonemergency = models.TextField(db_column='WaitingPeriodNonEmergency', blank=True, null=True)  # Field name made lowercase.
    waitingperiodpreexisting = models.TextField(db_column='WaitingPeriodPreExisting', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'H1_Ambulance_WaitingPeriod'


class H2AmbulanceAmbulanceservicelimitemergency(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    servicecountlimit = models.TextField(db_column='ServiceCountLimit', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'H2_Ambulance_AmbulanceServiceLimitEmergency'


class H3AmbulanceAmbulanceservicelimitnonemergency(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    limitperperson = models.FloatField(db_column='LimitPerPerson', blank=True, null=True)  # Field name made lowercase.
    limitperpolicy = models.FloatField(db_column='LimitPerPolicy', blank=True, null=True)  # Field name made lowercase.
    servicecountlimit = models.TextField(db_column='ServiceCountLimit', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'H3_Ambulance_AmbulanceServiceLimitNonEmergency'


class H4AmbulanceAmbulanceotherproviderbenefit(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    all = models.TextField(db_column='ALL', blank=True, null=True)  # Field name made lowercase.
    nsw = models.TextField(db_column='NSW', blank=True, null=True)  # Field name made lowercase.
    vic = models.TextField(db_column='VIC', blank=True, null=True)  # Field name made lowercase.
    qld = models.TextField(db_column='QLD', blank=True, null=True)  # Field name made lowercase.
    tas = models.TextField(db_column='TAS', blank=True, null=True)  # Field name made lowercase.
    nt = models.TextField(db_column='NT', blank=True, null=True)  # Field name made lowercase.
    sa = models.TextField(db_column='SA', blank=True, null=True)  # Field name made lowercase.
    wa = models.TextField(db_column='WA', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'H4_Ambulance_AmbulanceOtherProviderBenefit'


class PhiSummary(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    funditemid = models.TextField(db_column='FundItemID', blank=True, null=True)  # Field name made lowercase.
    name = models.TextField(db_column='Name', blank=True, null=True)  # Field name made lowercase.
    premiumnorebate = models.FloatField(db_column='PremiumNoRebate', blank=True, null=True)  # Field name made lowercase.
    premiumhospitalcomponent = models.FloatField(db_column='PremiumHospitalComponent', blank=True, null=True)  # Field name made lowercase.
    productgroupcode = models.TextField(db_column='ProductGroupCode', blank=True, null=True)  # Field name made lowercase.
    productstatus = models.TextField(db_column='ProductStatus', blank=True, null=True)  # Field name made lowercase.
    producttype = models.TextField(db_column='ProductType', blank=True, null=True)  # Field name made lowercase.
    state = models.TextField(db_column='State', blank=True, null=True)  # Field name made lowercase.
    availableurl = models.TextField(db_column='AvailableURL', blank=True, null=True)  # Field name made lowercase.
    producturl = models.TextField(db_column='ProductURL', blank=True, null=True)  # Field name made lowercase.
    fundname = models.TextField(db_column='FundName', blank=True, null=True)  # Field name made lowercase.
    website = models.TextField(db_column='Website', blank=True, null=True)  # Field name made lowercase.
    iscorporate = models.BooleanField(db_column='IsCorporate', blank=True, null=True)  # Field name made lowercase.
    single = models.BooleanField(db_column='Single', blank=True, null=True)  # Field name made lowercase.
    couple = models.BooleanField(db_column='Couple', blank=True, null=True)  # Field name made lowercase.
    family = models.BooleanField(db_column='Family', blank=True, null=True)  # Field name made lowercase.
    singleparentfamily = models.BooleanField(db_column='SingleParentFamily', blank=True, null=True)  # Field name made lowercase.
    childrenonly = models.BooleanField(db_column='ChildrenOnly', blank=True, null=True)  # Field name made lowercase.
    extendedfamily = models.BooleanField(db_column='ExtendedFamily', blank=True, null=True)  # Field name made lowercase.
    singleanydependants = models.BooleanField(db_column='SingleAnyDependants', blank=True, null=True)  # Field name made lowercase.
    coupleanydependants = models.BooleanField(db_column='CoupleAnyDependants', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PHI_Summary'


class PhiSummarygeneralservice(models.Model):
    productitemid = models.TextField(db_column='ProductItemID', blank=True, null=True)  # Field name made lowercase.
    dentalgeneral = models.BooleanField(db_column='DentalGeneral', blank=True, null=True)  # Field name made lowercase.
    dentalmajor = models.BooleanField(db_column='DentalMajor', blank=True, null=True)  # Field name made lowercase.
    optical = models.BooleanField(db_column='Optical', blank=True, null=True)  # Field name made lowercase.
    physiotherapy = models.BooleanField(db_column='Physiotherapy', blank=True, null=True)  # Field name made lowercase.
    chiropractic = models.BooleanField(db_column='Chiropractic', blank=True, null=True)  # Field name made lowercase.
    healthmanagement = models.BooleanField(db_column='HealthManagement', blank=True, null=True)  # Field name made lowercase.
    podiatry = models.BooleanField(db_column='Podiatry', blank=True, null=True)  # Field name made lowercase.
    acupuncture = models.BooleanField(db_column='Acupuncture', blank=True, null=True)  # Field name made lowercase.
    hearingaids = models.BooleanField(db_column='HearingAids', blank=True, null=True)  # Field name made lowercase.
    psychology = models.BooleanField(db_column='Psychology', blank=True, null=True)  # Field name made lowercase.
    orthodontic = models.BooleanField(db_column='Orthodontic', blank=True, null=True)  # Field name made lowercase.
    glucosemonitor = models.BooleanField(db_column='GlucoseMonitor', blank=True, null=True)  # Field name made lowercase.
    dietetics = models.BooleanField(db_column='Dietetics', blank=True, null=True)  # Field name made lowercase.
    homenursing = models.BooleanField(db_column='HomeNursing', blank=True, null=True)  # Field name made lowercase.
    orthotics = models.BooleanField(db_column='Orthotics', blank=True, null=True)  # Field name made lowercase.
    antenatalpostnatal = models.BooleanField(db_column='AntenatalPostnatal', blank=True, null=True)  # Field name made lowercase.
    orthoptics = models.BooleanField(db_column='Orthoptics', blank=True, null=True)  # Field name made lowercase.
    speechtherapy = models.BooleanField(db_column='SpeechTherapy', blank=True, null=True)  # Field name made lowercase.
    remedialmassage = models.BooleanField(db_column='RemedialMassage', blank=True, null=True)  # Field name made lowercase.
    audiology = models.BooleanField(db_column='Audiology', blank=True, null=True)  # Field name made lowercase.
    occupationaltherapy = models.BooleanField(db_column='OccupationalTherapy', blank=True, null=True)  # Field name made lowercase.
    vaccinations = models.BooleanField(db_column='Vaccinations', blank=True, null=True)  # Field name made lowercase.
    endodontic = models.BooleanField(db_column='Endodontic', blank=True, null=True)  # Field name made lowercase.
    exercisephysiology = models.BooleanField(db_column='ExercisePhysiology', blank=True, null=True)  # Field name made lowercase.
    osteopathy = models.BooleanField(db_column='Osteopathy', blank=True, null=True)  # Field name made lowercase.
    chineseherbalmedicine = models.BooleanField(db_column='ChineseHerbalMedicine', blank=True, null=True)  # Field name made lowercase.
    nonpbs = models.BooleanField(db_column='NonPBS', blank=True, null=True)  # Field name made lowercase.

    class Meta:
        managed = False
        db_table = 'PHI_SummaryGeneralService'
