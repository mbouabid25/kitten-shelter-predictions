# Proportional Hazards Diagnostics (2025-12-25)

## Detected Violations
- Violating covariates: None

## Base Model Metrics
- Concordance (train/test): 0.187 / 0.491

## Mitigation
- No mitigation applied.

## Lifelines Check Assumptions Output

```
The ``p_value_threshold`` is set at 0.05. Even under the null hypothesis of no violations, some
covariates will be below the threshold by chance. This is compounded when there are many covariates.
Similarly, when there are lots of observations, even minor deviances from the proportional hazard
assumption will be flagged.

With that in mind, it's best to use a combination of statistical tests and visual tests to determine
the most serious violations. Produce visual plots using ``check_assumptions(..., show_plots=True)``
and looking for non-constant lines. See link [A] below for a full example.

<lifelines.StatisticalResult: proportional_hazard_test>
 null_distribution = chi squared
degrees_of_freedom = 1
             model = <lifelines.CoxPHFitter: fitted with 2850 total observations, 2483 right-censored observations>
         test_name = proportional_hazard_test

---
                                                                               test_statistic   p  -log2(p)
categorical__intake_animal_type_Bird                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_animal_type_Cat                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_animal_type_Dog                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_animal_type_Livestock                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_animal_type_Other                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Airedale Terrier Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Alaskan Husky                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Alaskan Husky Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Bulldog Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Curl Shorthair Mix                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Foxhound Mix                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Pit Bull Terrier                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Pit Bull Terrier Mix                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Pit Bull Terrier/Dachshund            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Shorthair Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Staffordshire Terrier                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_American Staffordshire Terrier Mix             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Anatol Shepherd                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Anatol Shepherd Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Anatol Shepherd/Labrador Retriever             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Angora Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog Mix                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Australian Shepherd      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Basenji                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Bull Terrier             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/German Shepherd          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Great Pyrenees           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Labrador Retriever       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Cattle Dog/Staffordshire            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Kelpie Mix                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Kelpie/Border Collie                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Shepherd                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Australian Shepherd Mix                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bantam Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound/Australian Cattle Dog             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound/Beagle                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound/Labrador Retriever                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Basset Hound/Pointer                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bat                                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bat Mix                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Beagle Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Beagle/Black Mouth Cur                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Beagle/Labrador Retriever                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Beagle/Pug                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Beauceron Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Belgian Malinois                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Belgian Malinois Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Belgian Malinois/Australian Shepherd           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Belgian Sheepdog Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Belgian Tervuren/German Shepherd               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bernese Mountain Dog Mix                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bichon Frise Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur/American Staffordshire Terrier km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur/Boxer                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur/Doberman Pinsch                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black Mouth Cur/German Shepherd                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Black/Tan Hound Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bloodhound Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Blue Lacy Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bluetick Hound Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Australian Cattle Dog            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Boxer                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Cardigan Welsh Corgi             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/German Shepherd                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Great Pyrenees                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Greyhound                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Collie/Labrador Retriever               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Terrier Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Terrier/Chihuahua Shorthair             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Border Terrier/Yorkshire Terrier               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boston Terrier Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boston Terrier/Pit Bull                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boxer                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boxer Mix                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boxer/American Bulldog                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boxer/Chinese Sharpei                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Boxer/Pointer                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bruss Griffon Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bull Terrier                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bull Terrier Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bull Terrier/Boxer                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bulldog Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bulldog/Pit Bull                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Bulldog/Staffordshire                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cairn Terrier                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cairn Terrier Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cairn Terrier/Miniature Schnauzer              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Canaan Dog Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cane Corso Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cardigan Welsh Corgi Mix                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cardigan Welsh Corgi/Chihuahua Shorthair       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cardigan Welsh Corgi/Jack Russell Terrier      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cardigan Welsh Corgi/Labrador Retriever        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Carolina Dog Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Catahoula                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Catahoula Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cavalier Span                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chicken                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chicken Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Longhair                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Longhair Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Longhair/Pomeranian                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair Mix                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Beagle                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Border Terrier             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Collie Smooth              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Dachshund                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Jack Russell Terrier       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Mexican Hairless           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Pit Bull                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Pomeranian                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Pug                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Rat Terrier                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Shih Tzu                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chihuahua Shorthair/Wire Hair Fox Terrier      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chinese Sharpei Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chow Chow Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Chow Chow/Rottweiler                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cockatoo                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cocker Spaniel                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cocker Spaniel Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Cocker Spaniel/Labrador Retriever              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Collie Rough/Great Pyrenees                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Collie Smooth Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Longhair Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Longhair/Chihuahua Longhair          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Longhair/Chihuahua Shorthair         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Wirehair                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Wirehair Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund Wirehair/Chihuahua Shorthair         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund/Chihuahua Shorthair                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund/Italian Greyhound                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund/Rat Terrier                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dachshund/Swedish Vallhund                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dalmatian Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Doberman Pinsch                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Doberman Pinsch Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Doberman Pinsch/Black Mouth Cur                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Longhair                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Longhair Mix                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Medium Hair                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Medium Hair Mix                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Shorthair                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Domestic Shorthair Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Duck                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Duck Mix                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dutch Shepherd                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Dutch Shepherd Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_English Bulldog Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_English Bulldog/Boxer                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_English Pointer Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_English Spot Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_English Springer Spaniel Mix                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Feist Mix                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Ferret                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Finnish Spitz                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Flat Coat Retriever Mix                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_French Bulldog                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Alaskan Husky                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Catahoula                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Chow Chow                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Collie Rough                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Great Pyrenees                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Labrador Retriever             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Queensland Heeler              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Redbone Hound                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Rottweiler                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shepherd/Siberian Husky                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Shorthair Pointer Mix                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_German Wirehaired Pointer Mix                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Goat Mix                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Golden Retriever Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Golden Retriever/Great Pyrenees                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Golden Retriever/Labrador Retriever            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Goose Mix                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Grackle Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Dane                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Dane Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Dane/Australian Cattle Dog               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Dane/Catahoula                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Pyrenees                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Pyrenees Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Pyrenees/Anatol Shepherd                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Pyrenees/Australian Cattle Dog           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Great Pyrenees/Labrador Retriever              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Greyhound                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Greyhound Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Guinea Pig                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Guinea Pig Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Hamster                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Harrier Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Havanese Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Himalayan Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier Mix                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier/Australian Cattle Dog     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier/Beagle                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier/Chihuahua Shorthair       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jack Russell Terrier/Dachshund                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jindo                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Jindo Mix                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Keeshond Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Anatol Shepherd             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Australian Cattle Dog       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Australian Kelpie           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Australian Shepherd         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Beagle                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Border Collie               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Catahoula                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Chinese Sharpei             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Chow Chow                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/German Shepherd             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Golden Retriever            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Great Pyrenees              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Pembroke Welsh Corgi        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Pit Bull                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Pointer                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Siberian Husky              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Smooth Fox Terrier          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Standard Schnauzer          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Labrador Retriever/Whippet                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Lhasa Apso Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Lizard                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Lizard Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Maine Coon Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Maltese                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Maltese Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Maltese/Miniature Poodle                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Manchester Terrier Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Manchester Terrier/Chihuahua Shorthair         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Manx Mix                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Mastiff Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Mastiff/Pit Bull                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Pinscher                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Pinscher Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Poodle                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Poodle Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Poodle/Cairn Terrier                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Poodle/Cocker Spaniel                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Poodle/Maltese                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Schnauzer                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Miniature Schnauzer Mix                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Mouse Mix                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Neapolitan Mastiff Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Norfolk Terrier                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Norwich Terrier                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Norwich Terrier Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Old English Bulldog Mix                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Opossum                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Parakeet                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Parakeet Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Parson Russell Terrier Mix                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pbgv Mix                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Peafowl                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pekingese Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pembroke Welsh Corgi Mix                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pembroke Welsh Corgi/Dachshund                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pharaoh Hound Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pig Mix                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pigeon Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Boston Terrier                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Boxer                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Chihuahua Shorthair                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Chinese Sharpei                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Dalmatian                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/German Shepherd                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pit Bull/Labrador Retriever                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Plott Hound Mix                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Plott Hound/Blue Lacy                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Plott Hound/Labrador Retriever                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pointer                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pointer Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pointer/Boxer                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pointer/Labrador Retriever                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pointer/Pit Bull                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pomeranian                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pomeranian Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Presa Canario Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pug                                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pug Mix                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pug/Border Terrier                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Pug/Chihuahua Shorthair                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Queensland Heeler                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Queensland Heeler Mix                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rabbit Sh                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rabbit Sh Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Raccoon                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Ragdoll Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rat Terrier Mix                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rat Terrier/Cardigan Welsh Corgi               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rat Terrier/Chihuahua Shorthair                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Redbone Hound                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Redbone Hound Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Redbone Hound/Dachshund                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rex Mix                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rhod Ridgeback Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rhod Ridgeback/Australian Cattle Dog           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Ringtail Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rottweiler                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rottweiler Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Rottweiler/English Bulldog                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Russian Blue                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Russian Blue Mix                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Schnauzer Giant Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Scottish Terrier                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Scottish Terrier/Basset Hound                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Shiba Inu Mix                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Shih Tzu                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Shih Tzu Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Shih Tzu/Pug                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Siamese                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Siamese Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Siberian Husky                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Siberian Husky Mix                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Siberian Husky/Labrador Retriever              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Silkie Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Skunk                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Snowshoe Mix                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_St. Bernard Rough Coat Mix                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Staffordshire                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Staffordshire Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Standard Poodle Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Standard Schnauzer Mix                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Swedish Vallhund Mix                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Tibetan Terrier Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Toy Fox Terrier Mix                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Toy Poodle                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Toy Poodle Mix                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Treeing Cur Mix                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Treeing Walker Coonhound/German Shepherd       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Turtle Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Vizsla Mix                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Weimaraner/Vizsla                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_West Highland                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_West Highland Mix                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_West Highland/Yorkshire Terrier                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Whippet Mix                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Yorkshire Terrier                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Yorkshire Terrier Mix                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_breed_Yorkshire Terrier/Miniature Poodle             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Agouti                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Brindle                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Brindle/White                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Smoke                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Smoke/White                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Tabby                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black Tabby/White                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Black Brindle                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Black Smoke                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Blue Tick                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Brown                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Brown Brindle                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Buff                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Cream                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Gray                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Red                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Silver                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Tan                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Tricolor                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Black/Yellow                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Cream/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Merle                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Merle/Black                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Merle/Tan                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Merle/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Point/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Tabby                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Tabby/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Tick/Black                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue Tiger/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue/Black                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue/Gray                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue/Tan                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue/Tricolor                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Blue/White                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Brindle                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Brindle/Black                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Brindle/White                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Merle                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Merle/Tan                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Merle/White                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Tabby                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Tabby/White                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown Tiger                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Brown                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Red Tick                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Tan                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Tricolor                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Brown/Yellow                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Buff                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Buff/Gray                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Buff/White                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Calico                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Calico Point                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Chocolate                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Chocolate/Tan                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Chocolate/White                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream Tabby                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream Tabby/White                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream/Tan                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Cream/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Fawn                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Fawn/Black                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Fawn/White                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Flame Point                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gold                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gold/Cream                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gold/White                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray Tabby                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray Tabby/Black                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray Tabby/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray/Black                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray/Blue                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray/Gray                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray/Silver                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Gray/White                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Green                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Green/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Green/Blue                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Lilac Point                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Liver/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Lynx Point                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Lynx Point/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange Tabby                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange Tabby/Cream                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange Tabby/White                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange/Brown                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange/Tan                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Orange/White                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Pink                                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red                                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red Merle                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red Tick/White                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red/Black                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red/Cream                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red/Tan                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Red/White                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Sable                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Sable/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Sable/Buff                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Sable/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Seal Point                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Seal Point/Brown                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Seal Point/White                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver Lynx Point/Gray                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver Tabby                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver Tabby/White                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver/Black                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver/Brown                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Silver/Red                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tan                                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tan/Black                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tan/Brown                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tan/Tan                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tan/White                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Torbie                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Torbie/Gray                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Torbie/White                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tortie                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tortie Point                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tortie Point/White                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tortie/White                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tricolor                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tricolor/Brown                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tricolor/Brown Merle                           km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tricolor/Red                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Tricolor/White                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Black                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Blue                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Blue Merle                               km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Blue Tick                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Brown                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Brown Brindle                            km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Brown Tabby                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Chocolate                                km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Cream                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Cream Tabby                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Gray                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Orange                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Orange Tabby                             km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Red                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Red Tick                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Tan                                      km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Tortie                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Tricolor                                 km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/White                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_White/Yellow                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Yellow                                         km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Yellow/Black                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_color_Yellow/White                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_season_fall                                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_season_spring                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_season_summer                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_season_winter                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_sex_upon_intake_Intact Female                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_sex_upon_intake_Intact Male                          km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_sex_upon_intake_Neutered Male                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_sex_upon_intake_Spayed Female                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
categorical__intake_sex_upon_intake_Unknown                              km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__has_name                                                        km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__intake_month                                                    km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__is_black_color                                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__is_senior                                                       km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__kitten_season                                                   km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__name_length                                                     km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN
numeric__weekend_intake                                                  km               NaN NaN       NaN
                                                                         rank             NaN NaN       NaN


1. Variable 'categorical__intake_animal_type_Bird' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_animal_type_Bird', ...]` in the call in `.fit`. See documentation in
link [E] below.

2. Variable 'categorical__intake_animal_type_Cat' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_animal_type_Cat', ...]` in the call in `.fit`. See documentation in
link [E] below.

3. Variable 'categorical__intake_animal_type_Dog' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_animal_type_Dog', ...]` in the call in `.fit`. See documentation in
link [E] below.

4. Variable 'categorical__intake_animal_type_Livestock' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_animal_type_Livestock' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_animal_type_Livestock' using pd.cut, and
then specify it in `strata=['categorical__intake_animal_type_Livestock', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


5. Variable 'categorical__intake_animal_type_Other' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_animal_type_Other', ...]` in the call in `.fit`. See documentation in
link [E] below.

6. Variable 'categorical__intake_sex_upon_intake_Intact Female' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_sex_upon_intake_Intact Female', ...]` in the call in `.fit`. See
documentation in link [E] below.

7. Variable 'categorical__intake_sex_upon_intake_Intact Male' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_sex_upon_intake_Intact Male', ...]` in the call in `.fit`. See
documentation in link [E] below.

8. Variable 'categorical__intake_sex_upon_intake_Neutered Male' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_sex_upon_intake_Neutered Male', ...]` in the call in `.fit`. See
documentation in link [E] below.

9. Variable 'categorical__intake_sex_upon_intake_Spayed Female' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_sex_upon_intake_Spayed Female', ...]` in the call in `.fit`. See
documentation in link [E] below.

10. Variable 'categorical__intake_sex_upon_intake_Unknown' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_sex_upon_intake_Unknown', ...]` in the call in `.fit`. See
documentation in link [E] below.

11. Variable 'categorical__intake_breed_Airedale Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Airedale Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Airedale Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Airedale Terrier Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


12. Variable 'categorical__intake_breed_Alaskan Husky' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Alaskan Husky' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Alaskan Husky' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Alaskan Husky', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


13. Variable 'categorical__intake_breed_Alaskan Husky Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Alaskan Husky Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Alaskan Husky Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Alaskan Husky Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


14. Variable 'categorical__intake_breed_American' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_American' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_American' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_American', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


15. Variable 'categorical__intake_breed_American Bulldog Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_American Bulldog Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

16. Variable 'categorical__intake_breed_American Curl Shorthair Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_American Curl Shorthair
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_American Curl Shorthair Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_American Curl Shorthair Mix',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


17. Variable 'categorical__intake_breed_American Foxhound Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_American Foxhound Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

18. Variable 'categorical__intake_breed_American Pit Bull Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_American Pit Bull
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_American Pit Bull Terrier' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_American Pit Bull Terrier', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


19. Variable 'categorical__intake_breed_American Pit Bull Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_American Pit Bull Terrier Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

20. Variable 'categorical__intake_breed_American Pit Bull Terrier/Dachshund' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_American Pit Bull
Terrier/Dachshund' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_American Pit Bull
Terrier/Dachshund' using pd.cut, and then specify it in `strata=['categorical__intake_breed_American
Pit Bull Terrier/Dachshund', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


21. Variable 'categorical__intake_breed_American Shorthair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_American Shorthair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

22. Variable 'categorical__intake_breed_American Staffordshire Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_American Staffordshire
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_American Staffordshire Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_American Staffordshire
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


23. Variable 'categorical__intake_breed_American Staffordshire Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_American Staffordshire Terrier Mix', ...]` in the call in
`.fit`. See documentation in link [E] below.

24. Variable 'categorical__intake_breed_Anatol Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Anatol Shepherd' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Anatol Shepherd' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Anatol Shepherd', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


25. Variable 'categorical__intake_breed_Anatol Shepherd Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Anatol Shepherd Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

26. Variable 'categorical__intake_breed_Anatol Shepherd/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Anatol Shepherd/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Anatol Shepherd/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Anatol Shepherd/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


27. Variable 'categorical__intake_breed_Angora Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Angora Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Angora Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Angora Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


28. Variable 'categorical__intake_breed_Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle Dog'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle Dog', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


29. Variable 'categorical__intake_breed_Australian Cattle Dog Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Australian Cattle Dog Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

30. Variable 'categorical__intake_breed_Australian Cattle Dog/Australian Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Australian Shepherd' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/Australian
Shepherd' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle
Dog/Australian Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


31. Variable 'categorical__intake_breed_Australian Cattle Dog/Basenji' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Basenji' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/Basenji'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle
Dog/Basenji', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


32. Variable 'categorical__intake_breed_Australian Cattle Dog/Bull Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Bull Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/Bull Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle Dog/Bull
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


33. Variable 'categorical__intake_breed_Australian Cattle Dog/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/German Shepherd' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/German
Shepherd' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle
Dog/German Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


34. Variable 'categorical__intake_breed_Australian Cattle Dog/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Great Pyrenees' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/Great
Pyrenees' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Cattle
Dog/Great Pyrenees', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


35. Variable 'categorical__intake_breed_Australian Cattle Dog/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Labrador Retriever' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle Dog/Labrador
Retriever' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian
Cattle Dog/Labrador Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


36. Variable 'categorical__intake_breed_Australian Cattle Dog/Staffordshire' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Cattle
Dog/Staffordshire' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Cattle
Dog/Staffordshire' using pd.cut, and then specify it in
`strata=['categorical__intake_breed_Australian Cattle Dog/Staffordshire', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


37. Variable 'categorical__intake_breed_Australian Kelpie Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Australian Kelpie Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

38. Variable 'categorical__intake_breed_Australian Kelpie/Border Collie' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Kelpie/Border
Collie' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Kelpie/Border Collie'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Australian Kelpie/Border
Collie', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


39. Variable 'categorical__intake_breed_Australian Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Australian Shepherd'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Australian Shepherd' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Australian Shepherd', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


40. Variable 'categorical__intake_breed_Australian Shepherd Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Australian Shepherd Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

41. Variable 'categorical__intake_breed_Bantam Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bantam Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bantam Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Bantam Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


42. Variable 'categorical__intake_breed_Basset Hound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Basset Hound', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


43. Variable 'categorical__intake_breed_Basset Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Basset Hound Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


44. Variable 'categorical__intake_breed_Basset Hound/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound/Australian
Cattle Dog' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound/Australian Cattle Dog'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Basset Hound/Australian
Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


45. Variable 'categorical__intake_breed_Basset Hound/Beagle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound/Beagle'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound/Beagle' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Basset Hound/Beagle', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


46. Variable 'categorical__intake_breed_Basset Hound/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Basset Hound/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


47. Variable 'categorical__intake_breed_Basset Hound/Pointer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Basset Hound/Pointer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Basset Hound/Pointer' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Basset Hound/Pointer', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


48. Variable 'categorical__intake_breed_Bat' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bat' might be incorrect.
That is, there may be non-linear terms missing. The proportional hazard test used is very sensitive
to incorrect functional forms. See documentation in link [D] below on how to specify a functional
form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bat' using pd.cut, and then specify
it in `strata=['categorical__intake_breed_Bat', ...]` in the call in `.fit`. See documentation in
link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


49. Variable 'categorical__intake_breed_Bat Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bat Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bat Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Bat Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


50. Variable 'categorical__intake_breed_Beagle Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Beagle Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

51. Variable 'categorical__intake_breed_Beagle/Black Mouth Cur' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Beagle/Black Mouth Cur'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Beagle/Black Mouth Cur' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Beagle/Black Mouth Cur', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


52. Variable 'categorical__intake_breed_Beagle/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Beagle/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Beagle/Labrador Retriever' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Beagle/Labrador Retriever', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


53. Variable 'categorical__intake_breed_Beagle/Pug' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Beagle/Pug' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Beagle/Pug' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Beagle/Pug', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


54. Variable 'categorical__intake_breed_Beauceron Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Beauceron Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Beauceron Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Beauceron Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


55. Variable 'categorical__intake_breed_Belgian Malinois' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Belgian Malinois' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Belgian Malinois' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Belgian Malinois', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


56. Variable 'categorical__intake_breed_Belgian Malinois Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Belgian Malinois Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Belgian Malinois Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Belgian Malinois Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


57. Variable 'categorical__intake_breed_Belgian Malinois/Australian Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Belgian
Malinois/Australian Shepherd' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Belgian Malinois/Australian
Shepherd' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Belgian
Malinois/Australian Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


58. Variable 'categorical__intake_breed_Belgian Sheepdog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Belgian Sheepdog Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Belgian Sheepdog Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Belgian Sheepdog Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


59. Variable 'categorical__intake_breed_Belgian Tervuren/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Belgian Tervuren/German
Shepherd' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Belgian Tervuren/German Shepherd'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Belgian Tervuren/German
Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


60. Variable 'categorical__intake_breed_Bernese Mountain Dog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bernese Mountain Dog
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bernese Mountain Dog Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Bernese Mountain Dog Mix', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


61. Variable 'categorical__intake_breed_Bichon Frise Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bichon Frise Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bichon Frise Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Bichon Frise Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


62. Variable 'categorical__intake_breed_Black Mouth Cur' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Black Mouth Cur' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Black Mouth Cur' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Black Mouth Cur', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


63. Variable 'categorical__intake_breed_Black Mouth Cur Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Black Mouth Cur Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

64. Variable 'categorical__intake_breed_Black Mouth Cur/American Staffordshire Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Black Mouth Cur/American
Staffordshire Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Black Mouth Cur/American
Staffordshire Terrier' using pd.cut, and then specify it in
`strata=['categorical__intake_breed_Black Mouth Cur/American Staffordshire Terrier', ...]` in the
call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


65. Variable 'categorical__intake_breed_Black Mouth Cur/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Black Mouth Cur/Boxer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Black Mouth Cur/Boxer' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Black Mouth Cur/Boxer', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


66. Variable 'categorical__intake_breed_Black Mouth Cur/Doberman Pinsch' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Black Mouth Cur/Doberman Pinsch', ...]` in the call in `.fit`.
See documentation in link [E] below.

67. Variable 'categorical__intake_breed_Black Mouth Cur/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Black Mouth Cur/German
Shepherd' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Black Mouth Cur/German Shepherd'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Black Mouth Cur/German
Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


68. Variable 'categorical__intake_breed_Black/Tan Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Black/Tan Hound Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Black/Tan Hound Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Black/Tan Hound Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


69. Variable 'categorical__intake_breed_Bloodhound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bloodhound Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bloodhound Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Bloodhound Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


70. Variable 'categorical__intake_breed_Blue Lacy Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Blue Lacy Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Blue Lacy Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Blue Lacy Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


71. Variable 'categorical__intake_breed_Bluetick Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bluetick Hound Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bluetick Hound Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Bluetick Hound Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


72. Variable 'categorical__intake_breed_Border Collie' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Border Collie', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


73. Variable 'categorical__intake_breed_Border Collie Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Border Collie Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

74. Variable 'categorical__intake_breed_Border Collie/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/Australian
Cattle Dog' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/Australian Cattle
Dog' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Border
Collie/Australian Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


75. Variable 'categorical__intake_breed_Border Collie/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/Boxer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/Boxer' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Border Collie/Boxer', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


76. Variable 'categorical__intake_breed_Border Collie/Cardigan Welsh Corgi' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/Cardigan
Welsh Corgi' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/Cardigan Welsh Corgi'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Collie/Cardigan
Welsh Corgi', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


77. Variable 'categorical__intake_breed_Border Collie/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/German
Shepherd' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/German Shepherd'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Collie/German
Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


78. Variable 'categorical__intake_breed_Border Collie/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/Great
Pyrenees' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/Great Pyrenees' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Collie/Great Pyrenees',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


79. Variable 'categorical__intake_breed_Border Collie/Greyhound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Collie/Greyhound'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Collie/Greyhound' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Collie/Greyhound', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


80. Variable 'categorical__intake_breed_Border Collie/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Border Collie/Labrador Retriever', ...]` in the call in `.fit`.
See documentation in link [E] below.

81. Variable 'categorical__intake_breed_Border Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Border Terrier Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


82. Variable 'categorical__intake_breed_Border Terrier/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Terrier/Chihuahua
Shorthair' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Terrier/Chihuahua Shorthair'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Terrier/Chihuahua
Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


83. Variable 'categorical__intake_breed_Border Terrier/Yorkshire Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Border Terrier/Yorkshire
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Border Terrier/Yorkshire Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Border Terrier/Yorkshire
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


84. Variable 'categorical__intake_breed_Boston Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boston Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boston Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Boston Terrier Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


85. Variable 'categorical__intake_breed_Boston Terrier/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boston Terrier/Pit Bull'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boston Terrier/Pit Bull' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Boston Terrier/Pit Bull', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


86. Variable 'categorical__intake_breed_Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boxer' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boxer' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Boxer', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


87. Variable 'categorical__intake_breed_Boxer Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Boxer Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

88. Variable 'categorical__intake_breed_Boxer/American Bulldog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boxer/American Bulldog'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boxer/American Bulldog' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Boxer/American Bulldog', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


89. Variable 'categorical__intake_breed_Boxer/Chinese Sharpei' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boxer/Chinese Sharpei'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boxer/Chinese Sharpei' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Boxer/Chinese Sharpei', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


90. Variable 'categorical__intake_breed_Boxer/Pointer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Boxer/Pointer' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Boxer/Pointer' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Boxer/Pointer', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


91. Variable 'categorical__intake_breed_Bruss Griffon Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bruss Griffon Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bruss Griffon Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Bruss Griffon Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


92. Variable 'categorical__intake_breed_Bull Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bull Terrier' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bull Terrier' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Bull Terrier', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


93. Variable 'categorical__intake_breed_Bull Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bull Terrier Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bull Terrier Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Bull Terrier Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


94. Variable 'categorical__intake_breed_Bull Terrier/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bull Terrier/Boxer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bull Terrier/Boxer' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Bull Terrier/Boxer', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


95. Variable 'categorical__intake_breed_Bulldog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bulldog Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bulldog Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Bulldog Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


96. Variable 'categorical__intake_breed_Bulldog/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bulldog/Pit Bull' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bulldog/Pit Bull' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Bulldog/Pit Bull', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


97. Variable 'categorical__intake_breed_Bulldog/Staffordshire' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Bulldog/Staffordshire'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Bulldog/Staffordshire' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Bulldog/Staffordshire', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


98. Variable 'categorical__intake_breed_Cairn Terrier' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Cairn Terrier', ...]` in the call in `.fit`. See documentation
in link [E] below.

99. Variable 'categorical__intake_breed_Cairn Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cairn Terrier Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cairn Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Cairn Terrier Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


100. Variable 'categorical__intake_breed_Cairn Terrier/Miniature Schnauzer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cairn Terrier/Miniature
Schnauzer' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cairn Terrier/Miniature Schnauzer'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Cairn Terrier/Miniature
Schnauzer', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


101. Variable 'categorical__intake_breed_Canaan Dog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Canaan Dog Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Canaan Dog Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Canaan Dog Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


102. Variable 'categorical__intake_breed_Cane Corso Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cane Corso Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cane Corso Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Cane Corso Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


103. Variable 'categorical__intake_breed_Cardigan Welsh Corgi Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cardigan Welsh Corgi
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cardigan Welsh Corgi Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Cardigan Welsh Corgi Mix', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


104. Variable 'categorical__intake_breed_Cardigan Welsh Corgi/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cardigan Welsh
Corgi/Chihuahua Shorthair' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cardigan Welsh Corgi/Chihuahua
Shorthair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Cardigan Welsh
Corgi/Chihuahua Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


105. Variable 'categorical__intake_breed_Cardigan Welsh Corgi/Jack Russell Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cardigan Welsh
Corgi/Jack Russell Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cardigan Welsh Corgi/Jack Russell
Terrier' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Cardigan Welsh
Corgi/Jack Russell Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


106. Variable 'categorical__intake_breed_Cardigan Welsh Corgi/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cardigan Welsh
Corgi/Labrador Retriever' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cardigan Welsh Corgi/Labrador
Retriever' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Cardigan Welsh
Corgi/Labrador Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


107. Variable 'categorical__intake_breed_Carolina Dog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Carolina Dog Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Carolina Dog Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Carolina Dog Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


108. Variable 'categorical__intake_breed_Catahoula' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Catahoula' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Catahoula' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Catahoula', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


109. Variable 'categorical__intake_breed_Catahoula Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Catahoula Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

110. Variable 'categorical__intake_breed_Cavalier Span' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cavalier Span' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cavalier Span' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Cavalier Span', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


111. Variable 'categorical__intake_breed_Chicken' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chicken' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chicken' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Chicken', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


112. Variable 'categorical__intake_breed_Chicken Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chicken Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

113. Variable 'categorical__intake_breed_Chihuahua Longhair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Longhair'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Longhair' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Chihuahua Longhair', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


114. Variable 'categorical__intake_breed_Chihuahua Longhair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chihuahua Longhair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

115. Variable 'categorical__intake_breed_Chihuahua Longhair/Pomeranian' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Longhair/Pomeranian' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Longhair/Pomeranian'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua
Longhair/Pomeranian', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


116. Variable 'categorical__intake_breed_Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chihuahua Shorthair', ...]` in the call in `.fit`. See
documentation in link [E] below.

117. Variable 'categorical__intake_breed_Chihuahua Shorthair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chihuahua Shorthair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

118. Variable 'categorical__intake_breed_Chihuahua Shorthair/Beagle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Shorthair/Beagle' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Beagle' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Beagle',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


119. Variable 'categorical__intake_breed_Chihuahua Shorthair/Border Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Shorthair/Border Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Border Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Border
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


120. Variable 'categorical__intake_breed_Chihuahua Shorthair/Collie Smooth' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Shorthair/Collie Smooth' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Collie Smooth'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Collie
Smooth', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


121. Variable 'categorical__intake_breed_Chihuahua Shorthair/Dachshund' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chihuahua Shorthair/Dachshund', ...]` in the call in `.fit`. See
documentation in link [E] below.

122. Variable 'categorical__intake_breed_Chihuahua Shorthair/Jack Russell Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Jack
Russell Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Jack Russell
Terrier' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua
Shorthair/Jack Russell Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


123. Variable 'categorical__intake_breed_Chihuahua Shorthair/Mexican Hairless' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Shorthair/Mexican Hairless' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Mexican
Hairless' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua
Shorthair/Mexican Hairless', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


124. Variable 'categorical__intake_breed_Chihuahua Shorthair/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Pit
Bull' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Pit Bull' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Pit Bull',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


125. Variable 'categorical__intake_breed_Chihuahua Shorthair/Pomeranian' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua
Shorthair/Pomeranian' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Pomeranian'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua
Shorthair/Pomeranian', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


126. Variable 'categorical__intake_breed_Chihuahua Shorthair/Pug' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Pug'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Pug' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Pug', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


127. Variable 'categorical__intake_breed_Chihuahua Shorthair/Rat Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Rat
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Rat Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Rat
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


128. Variable 'categorical__intake_breed_Chihuahua Shorthair/Shih Tzu' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Shih
Tzu' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Shih Tzu' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua Shorthair/Shih Tzu',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


129. Variable 'categorical__intake_breed_Chihuahua Shorthair/Wire Hair Fox Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chihuahua Shorthair/Wire
Hair Fox Terrier' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chihuahua Shorthair/Wire Hair Fox
Terrier' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Chihuahua
Shorthair/Wire Hair Fox Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


130. Variable 'categorical__intake_breed_Chinese Sharpei Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chinese Sharpei Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

131. Variable 'categorical__intake_breed_Chow Chow Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Chow Chow Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

132. Variable 'categorical__intake_breed_Chow Chow/Rottweiler' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Chow Chow/Rottweiler'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Chow Chow/Rottweiler' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Chow Chow/Rottweiler', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


133. Variable 'categorical__intake_breed_Cockatoo' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cockatoo' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cockatoo' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Cockatoo', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


134. Variable 'categorical__intake_breed_Cocker Spaniel' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cocker Spaniel' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cocker Spaniel' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Cocker Spaniel', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


135. Variable 'categorical__intake_breed_Cocker Spaniel Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cocker Spaniel Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cocker Spaniel Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Cocker Spaniel Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


136. Variable 'categorical__intake_breed_Cocker Spaniel/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Cocker Spaniel/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Cocker Spaniel/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Cocker Spaniel/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


137. Variable 'categorical__intake_breed_Collie Rough/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Collie Rough/Great
Pyrenees' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Collie Rough/Great Pyrenees' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Collie Rough/Great Pyrenees',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


138. Variable 'categorical__intake_breed_Collie Smooth Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Collie Smooth Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Collie Smooth Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Collie Smooth Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


139. Variable 'categorical__intake_breed_Dachshund' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Dachshund', ...]` in the call in `.fit`. See documentation in
link [E] below.

140. Variable 'categorical__intake_breed_Dachshund Longhair Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund Longhair Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Longhair Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund Longhair Mix', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


141. Variable 'categorical__intake_breed_Dachshund Longhair/Chihuahua Longhair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund
Longhair/Chihuahua Longhair' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Longhair/Chihuahua
Longhair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund
Longhair/Chihuahua Longhair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


142. Variable 'categorical__intake_breed_Dachshund Longhair/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund
Longhair/Chihuahua Shorthair' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Longhair/Chihuahua
Shorthair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund
Longhair/Chihuahua Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


143. Variable 'categorical__intake_breed_Dachshund Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Dachshund Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

144. Variable 'categorical__intake_breed_Dachshund Wirehair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund Wirehair'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Wirehair' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Dachshund Wirehair', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


145. Variable 'categorical__intake_breed_Dachshund Wirehair Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund Wirehair Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Wirehair Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund Wirehair Mix', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


146. Variable 'categorical__intake_breed_Dachshund Wirehair/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund
Wirehair/Chihuahua Shorthair' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund Wirehair/Chihuahua
Shorthair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund
Wirehair/Chihuahua Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


147. Variable 'categorical__intake_breed_Dachshund/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Dachshund/Chihuahua Shorthair', ...]` in the call in `.fit`. See
documentation in link [E] below.

148. Variable 'categorical__intake_breed_Dachshund/Italian Greyhound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund/Italian
Greyhound' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund/Italian Greyhound' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund/Italian Greyhound',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


149. Variable 'categorical__intake_breed_Dachshund/Rat Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund/Rat Terrier'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund/Rat Terrier' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund/Rat Terrier', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


150. Variable 'categorical__intake_breed_Dachshund/Swedish Vallhund' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dachshund/Swedish
Vallhund' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dachshund/Swedish Vallhund' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Dachshund/Swedish Vallhund',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


151. Variable 'categorical__intake_breed_Dalmatian Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dalmatian Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dalmatian Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Dalmatian Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


152. Variable 'categorical__intake_breed_Doberman Pinsch' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Doberman Pinsch' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Doberman Pinsch' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Doberman Pinsch', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


153. Variable 'categorical__intake_breed_Doberman Pinsch Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Doberman Pinsch Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

154. Variable 'categorical__intake_breed_Doberman Pinsch/Black Mouth Cur' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Doberman Pinsch/Black
Mouth Cur' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Doberman Pinsch/Black Mouth Cur'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Doberman Pinsch/Black Mouth
Cur', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


155. Variable 'categorical__intake_breed_Domestic Longhair' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Longhair', ...]` in the call in `.fit`. See
documentation in link [E] below.

156. Variable 'categorical__intake_breed_Domestic Longhair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Longhair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

157. Variable 'categorical__intake_breed_Domestic Medium Hair' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Medium Hair', ...]` in the call in `.fit`. See
documentation in link [E] below.

158. Variable 'categorical__intake_breed_Domestic Medium Hair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Medium Hair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

159. Variable 'categorical__intake_breed_Domestic Shorthair' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Shorthair', ...]` in the call in `.fit`. See
documentation in link [E] below.

160. Variable 'categorical__intake_breed_Domestic Shorthair Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Domestic Shorthair Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

161. Variable 'categorical__intake_breed_Duck' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Duck', ...]` in the call in `.fit`. See documentation in link
[E] below.

162. Variable 'categorical__intake_breed_Duck Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Duck Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Duck Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Duck Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


163. Variable 'categorical__intake_breed_Dutch Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dutch Shepherd' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dutch Shepherd' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Dutch Shepherd', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


164. Variable 'categorical__intake_breed_Dutch Shepherd Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Dutch Shepherd Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Dutch Shepherd Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Dutch Shepherd Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


165. Variable 'categorical__intake_breed_English Bulldog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_English Bulldog Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_English Bulldog Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_English Bulldog Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


166. Variable 'categorical__intake_breed_English Bulldog/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_English Bulldog/Boxer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_English Bulldog/Boxer' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_English Bulldog/Boxer', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


167. Variable 'categorical__intake_breed_English Pointer Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_English Pointer Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_English Pointer Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_English Pointer Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


168. Variable 'categorical__intake_breed_English Spot Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_English Spot Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_English Spot Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_English Spot Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


169. Variable 'categorical__intake_breed_English Springer Spaniel Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_English Springer Spaniel
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_English Springer Spaniel Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_English Springer Spaniel Mix',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


170. Variable 'categorical__intake_breed_Feist Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Feist Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Feist Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Feist Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


171. Variable 'categorical__intake_breed_Ferret' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Ferret' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Ferret' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Ferret', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


172. Variable 'categorical__intake_breed_Finnish Spitz' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Finnish Spitz' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Finnish Spitz' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Finnish Spitz', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


173. Variable 'categorical__intake_breed_Flat Coat Retriever Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Flat Coat Retriever Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

174. Variable 'categorical__intake_breed_French Bulldog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_French Bulldog' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_French Bulldog' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_French Bulldog', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


175. Variable 'categorical__intake_breed_German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_German Shepherd', ...]` in the call in `.fit`. See documentation
in link [E] below.

176. Variable 'categorical__intake_breed_German Shepherd Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_German Shepherd Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

177. Variable 'categorical__intake_breed_German Shepherd/Alaskan Husky' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Alaskan
Husky' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Alaskan Husky'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Alaskan
Husky', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


178. Variable 'categorical__intake_breed_German Shepherd/Catahoula' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German
Shepherd/Catahoula' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Catahoula' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Catahoula', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


179. Variable 'categorical__intake_breed_German Shepherd/Chow Chow' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Chow
Chow' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Chow Chow' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Chow Chow', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


180. Variable 'categorical__intake_breed_German Shepherd/Collie Rough' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Collie
Rough' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Collie Rough' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Collie Rough',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


181. Variable 'categorical__intake_breed_German Shepherd/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Great
Pyrenees' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Great Pyrenees'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Great
Pyrenees', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


182. Variable 'categorical__intake_breed_German Shepherd/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


183. Variable 'categorical__intake_breed_German Shepherd/Queensland Heeler' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German
Shepherd/Queensland Heeler' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Queensland Heeler'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Queensland
Heeler', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


184. Variable 'categorical__intake_breed_German Shepherd/Redbone Hound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Redbone
Hound' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Redbone Hound'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Redbone
Hound', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


185. Variable 'categorical__intake_breed_German Shepherd/Rottweiler' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German
Shepherd/Rottweiler' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Rottweiler' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Rottweiler',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


186. Variable 'categorical__intake_breed_German Shepherd/Siberian Husky' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shepherd/Siberian
Husky' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shepherd/Siberian Husky'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shepherd/Siberian
Husky', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


187. Variable 'categorical__intake_breed_German Shorthair Pointer Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Shorthair Pointer
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Shorthair Pointer Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_German Shorthair Pointer Mix',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


188. Variable 'categorical__intake_breed_German Wirehaired Pointer Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_German Wirehaired
Pointer Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_German Wirehaired Pointer Mix'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_German Wirehaired Pointer
Mix', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


189. Variable 'categorical__intake_breed_Goat Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Goat Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Goat Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Goat Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


190. Variable 'categorical__intake_breed_Golden Retriever Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Golden Retriever Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Golden Retriever Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Golden Retriever Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


191. Variable 'categorical__intake_breed_Golden Retriever/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Golden Retriever/Great
Pyrenees' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Golden Retriever/Great Pyrenees'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Golden Retriever/Great
Pyrenees', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


192. Variable 'categorical__intake_breed_Golden Retriever/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Golden
Retriever/Labrador Retriever' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Golden Retriever/Labrador
Retriever' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Golden
Retriever/Labrador Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


193. Variable 'categorical__intake_breed_Goose Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Goose Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Goose Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Goose Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


194. Variable 'categorical__intake_breed_Grackle Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Grackle Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Grackle Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Grackle Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


195. Variable 'categorical__intake_breed_Great Dane' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Dane' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Dane' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Great Dane', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


196. Variable 'categorical__intake_breed_Great Dane Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Dane Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Dane Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Great Dane Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


197. Variable 'categorical__intake_breed_Great Dane/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Dane/Australian
Cattle Dog' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Dane/Australian Cattle Dog'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Great Dane/Australian
Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


198. Variable 'categorical__intake_breed_Great Dane/Catahoula' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Dane/Catahoula'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Dane/Catahoula' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Great Dane/Catahoula', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


199. Variable 'categorical__intake_breed_Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Pyrenees' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Pyrenees' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Great Pyrenees', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


200. Variable 'categorical__intake_breed_Great Pyrenees Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Great Pyrenees Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

201. Variable 'categorical__intake_breed_Great Pyrenees/Anatol Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Pyrenees/Anatol
Shepherd' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Pyrenees/Anatol Shepherd'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Great Pyrenees/Anatol
Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


202. Variable 'categorical__intake_breed_Great Pyrenees/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great
Pyrenees/Australian Cattle Dog' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Pyrenees/Australian Cattle
Dog' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Great
Pyrenees/Australian Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


203. Variable 'categorical__intake_breed_Great Pyrenees/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Great Pyrenees/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Great Pyrenees/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Great Pyrenees/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


204. Variable 'categorical__intake_breed_Greyhound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Greyhound' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Greyhound' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Greyhound', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


205. Variable 'categorical__intake_breed_Greyhound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Greyhound Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Greyhound Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Greyhound Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


206. Variable 'categorical__intake_breed_Guinea Pig' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Guinea Pig' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Guinea Pig' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Guinea Pig', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


207. Variable 'categorical__intake_breed_Guinea Pig Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Guinea Pig Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Guinea Pig Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Guinea Pig Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


208. Variable 'categorical__intake_breed_Hamster' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Hamster' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Hamster' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Hamster', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


209. Variable 'categorical__intake_breed_Harrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Harrier Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Harrier Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Harrier Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


210. Variable 'categorical__intake_breed_Havanese Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Havanese Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Havanese Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Havanese Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


211. Variable 'categorical__intake_breed_Himalayan Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Himalayan Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Himalayan Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Himalayan Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


212. Variable 'categorical__intake_breed_Jack Russell Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jack Russell Terrier'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jack Russell Terrier' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Jack Russell Terrier', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


213. Variable 'categorical__intake_breed_Jack Russell Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Jack Russell Terrier Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

214. Variable 'categorical__intake_breed_Jack Russell Terrier/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jack Russell
Terrier/Australian Cattle Dog' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jack Russell Terrier/Australian
Cattle Dog' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Jack Russell
Terrier/Australian Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


215. Variable 'categorical__intake_breed_Jack Russell Terrier/Beagle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jack Russell
Terrier/Beagle' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jack Russell Terrier/Beagle' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Jack Russell Terrier/Beagle',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


216. Variable 'categorical__intake_breed_Jack Russell Terrier/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jack Russell
Terrier/Chihuahua Shorthair' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jack Russell Terrier/Chihuahua
Shorthair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Jack Russell
Terrier/Chihuahua Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


217. Variable 'categorical__intake_breed_Jack Russell Terrier/Dachshund' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jack Russell
Terrier/Dachshund' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jack Russell Terrier/Dachshund'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Jack Russell
Terrier/Dachshund', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


218. Variable 'categorical__intake_breed_Jindo' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jindo' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jindo' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Jindo', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


219. Variable 'categorical__intake_breed_Jindo Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Jindo Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Jindo Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Jindo Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


220. Variable 'categorical__intake_breed_Keeshond Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Keeshond Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Keeshond Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Keeshond Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


221. Variable 'categorical__intake_breed_Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever', ...]` in the call in `.fit`. See
documentation in link [E] below.

222. Variable 'categorical__intake_breed_Labrador Retriever Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

223. Variable 'categorical__intake_breed_Labrador Retriever/Anatol Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Anatol Shepherd' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Anatol Shepherd'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Anatol
Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


224. Variable 'categorical__intake_breed_Labrador Retriever/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Australian Cattle Dog' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Australian
Cattle Dog' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Australian Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


225. Variable 'categorical__intake_breed_Labrador Retriever/Australian Kelpie' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Australian Kelpie' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Australian
Kelpie' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Australian Kelpie', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


226. Variable 'categorical__intake_breed_Labrador Retriever/Australian Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Australian Shepherd' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Australian
Shepherd' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Australian Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


227. Variable 'categorical__intake_breed_Labrador Retriever/Beagle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Beagle' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Beagle' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Beagle', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


228. Variable 'categorical__intake_breed_Labrador Retriever/Border Collie' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever/Border Collie', ...]` in the call in `.fit`.
See documentation in link [E] below.

229. Variable 'categorical__intake_breed_Labrador Retriever/Catahoula' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Catahoula' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Catahoula' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Catahoula',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


230. Variable 'categorical__intake_breed_Labrador Retriever/Chinese Sharpei' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Chinese Sharpei' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Chinese Sharpei'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Chinese
Sharpei', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


231. Variable 'categorical__intake_breed_Labrador Retriever/Chow Chow' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador Retriever/Chow
Chow' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Chow Chow' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Chow Chow',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


232. Variable 'categorical__intake_breed_Labrador Retriever/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever/German Shepherd', ...]` in the call in
`.fit`. See documentation in link [E] below.

233. Variable 'categorical__intake_breed_Labrador Retriever/Golden Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Golden Retriever' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Golden
Retriever' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Golden Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


234. Variable 'categorical__intake_breed_Labrador Retriever/Great Pyrenees' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever/Great Pyrenees', ...]` in the call in `.fit`.
See documentation in link [E] below.

235. Variable 'categorical__intake_breed_Labrador Retriever/Pembroke Welsh Corgi' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Pembroke Welsh Corgi' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Pembroke Welsh
Corgi' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Pembroke Welsh Corgi', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


236. Variable 'categorical__intake_breed_Labrador Retriever/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Labrador Retriever/Pit Bull', ...]` in the call in `.fit`. See
documentation in link [E] below.

237. Variable 'categorical__intake_breed_Labrador Retriever/Pointer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Pointer' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Pointer' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Pointer',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


238. Variable 'categorical__intake_breed_Labrador Retriever/Siberian Husky' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Siberian Husky' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Siberian Husky'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Siberian
Husky', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


239. Variable 'categorical__intake_breed_Labrador Retriever/Smooth Fox Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Smooth Fox Terrier' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Smooth Fox
Terrier' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Smooth Fox Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


240. Variable 'categorical__intake_breed_Labrador Retriever/Standard Schnauzer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Standard Schnauzer' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Standard
Schnauzer' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador
Retriever/Standard Schnauzer', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


241. Variable 'categorical__intake_breed_Labrador Retriever/Whippet' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Labrador
Retriever/Whippet' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Labrador Retriever/Whippet' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Labrador Retriever/Whippet',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


242. Variable 'categorical__intake_breed_Lhasa Apso Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Lhasa Apso Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Lhasa Apso Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Lhasa Apso Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


243. Variable 'categorical__intake_breed_Lizard' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Lizard' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Lizard' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Lizard', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


244. Variable 'categorical__intake_breed_Lizard Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Lizard Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Lizard Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Lizard Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


245. Variable 'categorical__intake_breed_Maine Coon Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Maine Coon Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Maine Coon Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Maine Coon Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


246. Variable 'categorical__intake_breed_Maltese' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Maltese' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Maltese' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Maltese', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


247. Variable 'categorical__intake_breed_Maltese Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Maltese Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

248. Variable 'categorical__intake_breed_Maltese/Miniature Poodle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Maltese/Miniature
Poodle' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Maltese/Miniature Poodle' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Maltese/Miniature Poodle', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


249. Variable 'categorical__intake_breed_Manchester Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Manchester Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Manchester Terrier Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Manchester Terrier Mix', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


250. Variable 'categorical__intake_breed_Manchester Terrier/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Manchester
Terrier/Chihuahua Shorthair' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Manchester Terrier/Chihuahua
Shorthair' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Manchester
Terrier/Chihuahua Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


251. Variable 'categorical__intake_breed_Manx Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Manx Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Manx Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Manx Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


252. Variable 'categorical__intake_breed_Mastiff Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Mastiff Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Mastiff Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Mastiff Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


253. Variable 'categorical__intake_breed_Mastiff/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Mastiff/Pit Bull' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Mastiff/Pit Bull' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Mastiff/Pit Bull', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


254. Variable 'categorical__intake_breed_Miniature Pinscher' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature Pinscher'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Pinscher' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Miniature Pinscher', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


255. Variable 'categorical__intake_breed_Miniature Pinscher Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Miniature Pinscher Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

256. Variable 'categorical__intake_breed_Miniature Poodle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature Poodle' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Poodle' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Miniature Poodle', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


257. Variable 'categorical__intake_breed_Miniature Poodle Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Miniature Poodle Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

258. Variable 'categorical__intake_breed_Miniature Poodle/Cairn Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature Poodle/Cairn
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Poodle/Cairn Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Miniature Poodle/Cairn
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


259. Variable 'categorical__intake_breed_Miniature Poodle/Cocker Spaniel' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature Poodle/Cocker
Spaniel' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Poodle/Cocker Spaniel'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Miniature Poodle/Cocker
Spaniel', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


260. Variable 'categorical__intake_breed_Miniature Poodle/Maltese' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature
Poodle/Maltese' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Poodle/Maltese' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Miniature Poodle/Maltese', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


261. Variable 'categorical__intake_breed_Miniature Schnauzer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Miniature Schnauzer'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Miniature Schnauzer' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Miniature Schnauzer', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


262. Variable 'categorical__intake_breed_Miniature Schnauzer Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Miniature Schnauzer Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

263. Variable 'categorical__intake_breed_Mouse Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Mouse Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Mouse Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Mouse Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


264. Variable 'categorical__intake_breed_Neapolitan Mastiff Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Neapolitan Mastiff Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Neapolitan Mastiff Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Neapolitan Mastiff Mix', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


265. Variable 'categorical__intake_breed_Norfolk Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Norfolk Terrier' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Norfolk Terrier' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Norfolk Terrier', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


266. Variable 'categorical__intake_breed_Norwich Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Norwich Terrier' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Norwich Terrier' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Norwich Terrier', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


267. Variable 'categorical__intake_breed_Norwich Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Norwich Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Norwich Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Norwich Terrier Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


268. Variable 'categorical__intake_breed_Old English Bulldog Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Old English Bulldog Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Old English Bulldog Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Old English Bulldog Mix', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


269. Variable 'categorical__intake_breed_Opossum' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Opossum' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Opossum' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Opossum', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


270. Variable 'categorical__intake_breed_Parakeet' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Parakeet' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Parakeet' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Parakeet', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


271. Variable 'categorical__intake_breed_Parakeet Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Parakeet Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Parakeet Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Parakeet Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


272. Variable 'categorical__intake_breed_Parson Russell Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Parson Russell Terrier
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Parson Russell Terrier Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Parson Russell Terrier Mix',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


273. Variable 'categorical__intake_breed_Pbgv Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pbgv Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pbgv Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Pbgv Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


274. Variable 'categorical__intake_breed_Peafowl' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Peafowl' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Peafowl' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Peafowl', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


275. Variable 'categorical__intake_breed_Pekingese Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pekingese Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pekingese Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Pekingese Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


276. Variable 'categorical__intake_breed_Pembroke Welsh Corgi Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pembroke Welsh Corgi
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pembroke Welsh Corgi Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pembroke Welsh Corgi Mix', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


277. Variable 'categorical__intake_breed_Pembroke Welsh Corgi/Dachshund' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pembroke Welsh
Corgi/Dachshund' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pembroke Welsh Corgi/Dachshund'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Pembroke Welsh
Corgi/Dachshund', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


278. Variable 'categorical__intake_breed_Pharaoh Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pharaoh Hound Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pharaoh Hound Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Pharaoh Hound Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


279. Variable 'categorical__intake_breed_Pig Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pig Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pig Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Pig Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


280. Variable 'categorical__intake_breed_Pigeon Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pigeon Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pigeon Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Pigeon Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


281. Variable 'categorical__intake_breed_Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Pit Bull', ...]` in the call in `.fit`. See documentation in
link [E] below.

282. Variable 'categorical__intake_breed_Pit Bull Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Pit Bull Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

283. Variable 'categorical__intake_breed_Pit Bull/Boston Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/Boston Terrier'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/Boston Terrier' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pit Bull/Boston Terrier', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


284. Variable 'categorical__intake_breed_Pit Bull/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/Boxer' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/Boxer' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Pit Bull/Boxer', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


285. Variable 'categorical__intake_breed_Pit Bull/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/Chihuahua
Shorthair' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/Chihuahua Shorthair' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pit Bull/Chihuahua Shorthair',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


286. Variable 'categorical__intake_breed_Pit Bull/Chinese Sharpei' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/Chinese
Sharpei' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/Chinese Sharpei' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pit Bull/Chinese Sharpei', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


287. Variable 'categorical__intake_breed_Pit Bull/Dalmatian' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/Dalmatian'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/Dalmatian' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Pit Bull/Dalmatian', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


288. Variable 'categorical__intake_breed_Pit Bull/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pit Bull/German
Shepherd' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pit Bull/German Shepherd' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pit Bull/German Shepherd', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


289. Variable 'categorical__intake_breed_Pit Bull/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Pit Bull/Labrador Retriever', ...]` in the call in `.fit`. See
documentation in link [E] below.

290. Variable 'categorical__intake_breed_Plott Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Plott Hound Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

291. Variable 'categorical__intake_breed_Plott Hound/Blue Lacy' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Plott Hound/Blue Lacy'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Plott Hound/Blue Lacy' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Plott Hound/Blue Lacy', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


292. Variable 'categorical__intake_breed_Plott Hound/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Plott Hound/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Plott Hound/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Plott Hound/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


293. Variable 'categorical__intake_breed_Pointer' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Pointer', ...]` in the call in `.fit`. See documentation in link
[E] below.

294. Variable 'categorical__intake_breed_Pointer Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Pointer Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

295. Variable 'categorical__intake_breed_Pointer/Boxer' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pointer/Boxer' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pointer/Boxer' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Pointer/Boxer', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


296. Variable 'categorical__intake_breed_Pointer/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pointer/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pointer/Labrador Retriever' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pointer/Labrador Retriever',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


297. Variable 'categorical__intake_breed_Pointer/Pit Bull' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pointer/Pit Bull' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pointer/Pit Bull' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Pointer/Pit Bull', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


298. Variable 'categorical__intake_breed_Pomeranian' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pomeranian' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pomeranian' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Pomeranian', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


299. Variable 'categorical__intake_breed_Pomeranian Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pomeranian Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pomeranian Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Pomeranian Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


300. Variable 'categorical__intake_breed_Presa Canario Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Presa Canario Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Presa Canario Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Presa Canario Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


301. Variable 'categorical__intake_breed_Pug' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pug' might be incorrect.
That is, there may be non-linear terms missing. The proportional hazard test used is very sensitive
to incorrect functional forms. See documentation in link [D] below on how to specify a functional
form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pug' using pd.cut, and then specify
it in `strata=['categorical__intake_breed_Pug', ...]` in the call in `.fit`. See documentation in
link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


302. Variable 'categorical__intake_breed_Pug Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pug Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pug Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Pug Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


303. Variable 'categorical__intake_breed_Pug/Border Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pug/Border Terrier'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pug/Border Terrier' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Pug/Border Terrier', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


304. Variable 'categorical__intake_breed_Pug/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Pug/Chihuahua Shorthair'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Pug/Chihuahua Shorthair' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Pug/Chihuahua Shorthair', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


305. Variable 'categorical__intake_breed_Queensland Heeler' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Queensland Heeler' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Queensland Heeler' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Queensland Heeler', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


306. Variable 'categorical__intake_breed_Queensland Heeler Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Queensland Heeler Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

307. Variable 'categorical__intake_breed_Rabbit Sh' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Rabbit Sh', ...]` in the call in `.fit`. See documentation in
link [E] below.

308. Variable 'categorical__intake_breed_Rabbit Sh Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Rabbit Sh Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

309. Variable 'categorical__intake_breed_Raccoon' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Raccoon' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Raccoon' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Raccoon', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


310. Variable 'categorical__intake_breed_Ragdoll Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Ragdoll Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Ragdoll Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Ragdoll Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


311. Variable 'categorical__intake_breed_Rat Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Rat Terrier Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

312. Variable 'categorical__intake_breed_Rat Terrier/Cardigan Welsh Corgi' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rat Terrier/Cardigan
Welsh Corgi' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rat Terrier/Cardigan Welsh Corgi'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Rat Terrier/Cardigan Welsh
Corgi', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


313. Variable 'categorical__intake_breed_Rat Terrier/Chihuahua Shorthair' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rat Terrier/Chihuahua
Shorthair' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rat Terrier/Chihuahua Shorthair'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Rat Terrier/Chihuahua
Shorthair', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


314. Variable 'categorical__intake_breed_Redbone Hound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Redbone Hound' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Redbone Hound' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Redbone Hound', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


315. Variable 'categorical__intake_breed_Redbone Hound Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Redbone Hound Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Redbone Hound Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Redbone Hound Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


316. Variable 'categorical__intake_breed_Redbone Hound/Dachshund' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Redbone Hound/Dachshund'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Redbone Hound/Dachshund' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Redbone Hound/Dachshund', ...]`
in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


317. Variable 'categorical__intake_breed_Rex Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rex Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rex Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Rex Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


318. Variable 'categorical__intake_breed_Rhod Ridgeback Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rhod Ridgeback Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rhod Ridgeback Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Rhod Ridgeback Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


319. Variable 'categorical__intake_breed_Rhod Ridgeback/Australian Cattle Dog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rhod
Ridgeback/Australian Cattle Dog' might be incorrect. That is, there may be non-linear terms missing.
The proportional hazard test used is very sensitive to incorrect functional forms. See documentation
in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rhod Ridgeback/Australian Cattle
Dog' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Rhod
Ridgeback/Australian Cattle Dog', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


320. Variable 'categorical__intake_breed_Ringtail Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Ringtail Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Ringtail Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Ringtail Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


321. Variable 'categorical__intake_breed_Rottweiler' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rottweiler' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rottweiler' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Rottweiler', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


322. Variable 'categorical__intake_breed_Rottweiler Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Rottweiler Mix', ...]` in the call in `.fit`. See documentation
in link [E] below.

323. Variable 'categorical__intake_breed_Rottweiler/English Bulldog' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Rottweiler/English
Bulldog' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Rottweiler/English Bulldog' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Rottweiler/English Bulldog',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


324. Variable 'categorical__intake_breed_Russian Blue' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Russian Blue' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Russian Blue' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Russian Blue', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


325. Variable 'categorical__intake_breed_Russian Blue Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Russian Blue Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Russian Blue Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Russian Blue Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


326. Variable 'categorical__intake_breed_Schnauzer Giant Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Schnauzer Giant Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Schnauzer Giant Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Schnauzer Giant Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


327. Variable 'categorical__intake_breed_Scottish Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Scottish Terrier' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Scottish Terrier' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Scottish Terrier', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


328. Variable 'categorical__intake_breed_Scottish Terrier/Basset Hound' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Scottish Terrier/Basset
Hound' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Scottish Terrier/Basset Hound'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Scottish Terrier/Basset
Hound', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


329. Variable 'categorical__intake_breed_Shiba Inu Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Shiba Inu Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Shiba Inu Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Shiba Inu Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


330. Variable 'categorical__intake_breed_Shih Tzu' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Shih Tzu' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Shih Tzu' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Shih Tzu', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


331. Variable 'categorical__intake_breed_Shih Tzu Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Shih Tzu Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

332. Variable 'categorical__intake_breed_Shih Tzu/Pug' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Shih Tzu/Pug' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Shih Tzu/Pug' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Shih Tzu/Pug', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


333. Variable 'categorical__intake_breed_Siamese' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Siamese', ...]` in the call in `.fit`. See documentation in link
[E] below.

334. Variable 'categorical__intake_breed_Siamese Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Siamese Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

335. Variable 'categorical__intake_breed_Siberian Husky' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Siberian Husky' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Siberian Husky' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Siberian Husky', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


336. Variable 'categorical__intake_breed_Siberian Husky Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Siberian Husky Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

337. Variable 'categorical__intake_breed_Siberian Husky/Labrador Retriever' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Siberian Husky/Labrador
Retriever' might be incorrect. That is, there may be non-linear terms missing. The proportional
hazard test used is very sensitive to incorrect functional forms. See documentation in link [D]
below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Siberian Husky/Labrador Retriever'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Siberian Husky/Labrador
Retriever', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


338. Variable 'categorical__intake_breed_Silkie Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Silkie Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Silkie Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Silkie Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


339. Variable 'categorical__intake_breed_Skunk' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Skunk' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Skunk' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Skunk', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


340. Variable 'categorical__intake_breed_Snowshoe Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Snowshoe Mix', ...]` in the call in `.fit`. See documentation in
link [E] below.

341. Variable 'categorical__intake_breed_St. Bernard Rough Coat Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_St. Bernard Rough Coat
Mix' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_St. Bernard Rough Coat Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_St. Bernard Rough Coat Mix',
...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


342. Variable 'categorical__intake_breed_Staffordshire' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Staffordshire' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Staffordshire' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Staffordshire', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


343. Variable 'categorical__intake_breed_Staffordshire Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Staffordshire Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

344. Variable 'categorical__intake_breed_Standard Poodle Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Standard Poodle Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Standard Poodle Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Standard Poodle Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


345. Variable 'categorical__intake_breed_Standard Schnauzer Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Standard Schnauzer Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Standard Schnauzer Mix' using
pd.cut, and then specify it in `strata=['categorical__intake_breed_Standard Schnauzer Mix', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


346. Variable 'categorical__intake_breed_Swedish Vallhund Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Swedish Vallhund Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Swedish Vallhund Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Swedish Vallhund Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


347. Variable 'categorical__intake_breed_Tibetan Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Tibetan Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Tibetan Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Tibetan Terrier Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


348. Variable 'categorical__intake_breed_Toy Fox Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Toy Fox Terrier Mix'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Toy Fox Terrier Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Toy Fox Terrier Mix', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


349. Variable 'categorical__intake_breed_Toy Poodle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Toy Poodle' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Toy Poodle' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Toy Poodle', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


350. Variable 'categorical__intake_breed_Toy Poodle Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Toy Poodle Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Toy Poodle Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Toy Poodle Mix', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


351. Variable 'categorical__intake_breed_Treeing Cur Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Treeing Cur Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Treeing Cur Mix' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_Treeing Cur Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


352. Variable 'categorical__intake_breed_Treeing Walker Coonhound/German Shepherd' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Treeing Walker
Coonhound/German Shepherd' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Treeing Walker Coonhound/German
Shepherd' using pd.cut, and then specify it in `strata=['categorical__intake_breed_Treeing Walker
Coonhound/German Shepherd', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


353. Variable 'categorical__intake_breed_Turtle Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Turtle Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Turtle Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Turtle Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


354. Variable 'categorical__intake_breed_Vizsla Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Vizsla Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Vizsla Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Vizsla Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


355. Variable 'categorical__intake_breed_Weimaraner/Vizsla' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Weimaraner/Vizsla' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Weimaraner/Vizsla' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Weimaraner/Vizsla', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


356. Variable 'categorical__intake_breed_West Highland' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_West Highland' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_West Highland' using pd.cut, and
then specify it in `strata=['categorical__intake_breed_West Highland', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


357. Variable 'categorical__intake_breed_West Highland Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_West Highland Mix' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_West Highland Mix' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_West Highland Mix', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


358. Variable 'categorical__intake_breed_West Highland/Yorkshire Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_West Highland/Yorkshire
Terrier' might be incorrect. That is, there may be non-linear terms missing. The proportional hazard
test used is very sensitive to incorrect functional forms. See documentation in link [D] below on
how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_West Highland/Yorkshire Terrier'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_West Highland/Yorkshire
Terrier', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


359. Variable 'categorical__intake_breed_Whippet Mix' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Whippet Mix' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Whippet Mix' using pd.cut, and then
specify it in `strata=['categorical__intake_breed_Whippet Mix', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


360. Variable 'categorical__intake_breed_Yorkshire Terrier' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Yorkshire Terrier' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Yorkshire Terrier' using pd.cut,
and then specify it in `strata=['categorical__intake_breed_Yorkshire Terrier', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


361. Variable 'categorical__intake_breed_Yorkshire Terrier Mix' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_breed_Yorkshire Terrier Mix', ...]` in the call in `.fit`. See
documentation in link [E] below.

362. Variable 'categorical__intake_breed_Yorkshire Terrier/Miniature Poodle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_breed_Yorkshire
Terrier/Miniature Poodle' might be incorrect. That is, there may be non-linear terms missing. The
proportional hazard test used is very sensitive to incorrect functional forms. See documentation in
link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_breed_Yorkshire Terrier/Miniature Poodle'
using pd.cut, and then specify it in `strata=['categorical__intake_breed_Yorkshire Terrier/Miniature
Poodle', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


363. Variable 'categorical__intake_color_Agouti' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Agouti' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Agouti' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Agouti', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


364. Variable 'categorical__intake_color_Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black', ...]` in the call in `.fit`. See documentation in link
[E] below.

365. Variable 'categorical__intake_color_Black Brindle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Brindle' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Brindle' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Black Brindle', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


366. Variable 'categorical__intake_color_Black Brindle/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Brindle/White'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Brindle/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Black Brindle/White', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


367. Variable 'categorical__intake_color_Black Smoke' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Smoke' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Smoke' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black Smoke', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


368. Variable 'categorical__intake_color_Black Smoke/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Smoke/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Smoke/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Black Smoke/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


369. Variable 'categorical__intake_color_Black Tabby' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Tabby' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Tabby' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black Tabby', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


370. Variable 'categorical__intake_color_Black Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black Tabby/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black Tabby/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Black Tabby/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


371. Variable 'categorical__intake_color_Black/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

372. Variable 'categorical__intake_color_Black/Black Brindle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Black Brindle'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Black Brindle' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Black/Black Brindle', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


373. Variable 'categorical__intake_color_Black/Black Smoke' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Black Smoke' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Black Smoke' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Black/Black Smoke', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


374. Variable 'categorical__intake_color_Black/Blue Tick' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Blue Tick' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Blue Tick' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Black/Blue Tick', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


375. Variable 'categorical__intake_color_Black/Brown' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/Brown', ...]` in the call in `.fit`. See documentation in
link [E] below.

376. Variable 'categorical__intake_color_Black/Brown Brindle' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/Brown Brindle', ...]` in the call in `.fit`. See
documentation in link [E] below.

377. Variable 'categorical__intake_color_Black/Buff' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Buff' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Buff' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black/Buff', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


378. Variable 'categorical__intake_color_Black/Cream' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Cream' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Cream' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black/Cream', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


379. Variable 'categorical__intake_color_Black/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Gray' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Gray' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black/Gray', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


380. Variable 'categorical__intake_color_Black/Red' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Red' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Red' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Black/Red', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


381. Variable 'categorical__intake_color_Black/Silver' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Silver' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Silver' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Black/Silver', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


382. Variable 'categorical__intake_color_Black/Tan' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/Tan', ...]` in the call in `.fit`. See documentation in
link [E] below.

383. Variable 'categorical__intake_color_Black/Tricolor' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/Tricolor', ...]` in the call in `.fit`. See documentation
in link [E] below.

384. Variable 'categorical__intake_color_Black/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Black/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

385. Variable 'categorical__intake_color_Black/Yellow' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Black/Yellow' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Black/Yellow' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Black/Yellow', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


386. Variable 'categorical__intake_color_Blue' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue', ...]` in the call in `.fit`. See documentation in link
[E] below.

387. Variable 'categorical__intake_color_Blue Cream/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Cream/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Cream/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Cream/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


388. Variable 'categorical__intake_color_Blue Merle' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue Merle', ...]` in the call in `.fit`. See documentation in
link [E] below.

389. Variable 'categorical__intake_color_Blue Merle/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Merle/Black' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Merle/Black' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Merle/Black', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


390. Variable 'categorical__intake_color_Blue Merle/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Merle/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Merle/Tan' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Merle/Tan', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


391. Variable 'categorical__intake_color_Blue Merle/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue Merle/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

392. Variable 'categorical__intake_color_Blue Point/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Point/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Point/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Point/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


393. Variable 'categorical__intake_color_Blue Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue Tabby', ...]` in the call in `.fit`. See documentation in
link [E] below.

394. Variable 'categorical__intake_color_Blue Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue Tabby/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

395. Variable 'categorical__intake_color_Blue Tick/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Tick/Black' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Tick/Black' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Tick/Black', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


396. Variable 'categorical__intake_color_Blue Tiger/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue Tiger/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue Tiger/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue Tiger/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


397. Variable 'categorical__intake_color_Blue/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Blue/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


398. Variable 'categorical__intake_color_Blue/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue/Gray' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue/Gray' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Blue/Gray', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


399. Variable 'categorical__intake_color_Blue/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue/Tan' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Blue/Tan', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


400. Variable 'categorical__intake_color_Blue/Tricolor' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Blue/Tricolor' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Blue/Tricolor' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Blue/Tricolor', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


401. Variable 'categorical__intake_color_Blue/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Blue/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

402. Variable 'categorical__intake_color_Brown' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown', ...]` in the call in `.fit`. See documentation in link
[E] below.

403. Variable 'categorical__intake_color_Brown Brindle' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown Brindle', ...]` in the call in `.fit`. See documentation
in link [E] below.

404. Variable 'categorical__intake_color_Brown Brindle/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown Brindle/Black'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown Brindle/Black' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Brown Brindle/Black', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


405. Variable 'categorical__intake_color_Brown Brindle/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown Brindle/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

406. Variable 'categorical__intake_color_Brown Merle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown Merle' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown Merle' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Brown Merle', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


407. Variable 'categorical__intake_color_Brown Merle/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown Merle/Tan' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown Merle/Tan' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Brown Merle/Tan', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


408. Variable 'categorical__intake_color_Brown Merle/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown Merle/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown Merle/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Brown Merle/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


409. Variable 'categorical__intake_color_Brown Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown Tabby', ...]` in the call in `.fit`. See documentation in
link [E] below.

410. Variable 'categorical__intake_color_Brown Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown Tabby/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

411. Variable 'categorical__intake_color_Brown Tiger' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown Tiger' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown Tiger' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Brown Tiger', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


412. Variable 'categorical__intake_color_Brown/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

413. Variable 'categorical__intake_color_Brown/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown/Brown' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown/Brown' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Brown/Brown', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


414. Variable 'categorical__intake_color_Brown/Red Tick' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown/Red Tick' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown/Red Tick' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Brown/Red Tick', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


415. Variable 'categorical__intake_color_Brown/Tan' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown/Tan', ...]` in the call in `.fit`. See documentation in
link [E] below.

416. Variable 'categorical__intake_color_Brown/Tricolor' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown/Tricolor' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown/Tricolor' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Brown/Tricolor', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


417. Variable 'categorical__intake_color_Brown/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Brown/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

418. Variable 'categorical__intake_color_Brown/Yellow' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Brown/Yellow' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Brown/Yellow' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Brown/Yellow', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


419. Variable 'categorical__intake_color_Buff' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Buff', ...]` in the call in `.fit`. See documentation in link
[E] below.

420. Variable 'categorical__intake_color_Buff/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Buff/Gray' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Buff/Gray' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Buff/Gray', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


421. Variable 'categorical__intake_color_Buff/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Buff/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Buff/White' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Buff/White', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


422. Variable 'categorical__intake_color_Calico' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Calico', ...]` in the call in `.fit`. See documentation in link
[E] below.

423. Variable 'categorical__intake_color_Calico Point' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Calico Point' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Calico Point' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Calico Point', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


424. Variable 'categorical__intake_color_Chocolate' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Chocolate', ...]` in the call in `.fit`. See documentation in
link [E] below.

425. Variable 'categorical__intake_color_Chocolate/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Chocolate/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Chocolate/Tan' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Chocolate/Tan', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


426. Variable 'categorical__intake_color_Chocolate/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Chocolate/White', ...]` in the call in `.fit`. See documentation
in link [E] below.

427. Variable 'categorical__intake_color_Cream' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Cream', ...]` in the call in `.fit`. See documentation in link
[E] below.

428. Variable 'categorical__intake_color_Cream Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Cream Tabby', ...]` in the call in `.fit`. See documentation in
link [E] below.

429. Variable 'categorical__intake_color_Cream Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Cream Tabby/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Cream Tabby/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Cream Tabby/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


430. Variable 'categorical__intake_color_Cream/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Cream/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Cream/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Cream/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


431. Variable 'categorical__intake_color_Cream/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Cream/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Cream/Tan' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Cream/Tan', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


432. Variable 'categorical__intake_color_Cream/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Cream/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Cream/White' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Cream/White', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


433. Variable 'categorical__intake_color_Fawn' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Fawn', ...]` in the call in `.fit`. See documentation in link
[E] below.

434. Variable 'categorical__intake_color_Fawn/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Fawn/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Fawn/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Fawn/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


435. Variable 'categorical__intake_color_Fawn/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Fawn/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

436. Variable 'categorical__intake_color_Flame Point' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Flame Point' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Flame Point' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Flame Point', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


437. Variable 'categorical__intake_color_Gold' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Gold', ...]` in the call in `.fit`. See documentation in link
[E] below.

438. Variable 'categorical__intake_color_Gold/Cream' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gold/Cream' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gold/Cream' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gold/Cream', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


439. Variable 'categorical__intake_color_Gold/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gold/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gold/White' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gold/White', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


440. Variable 'categorical__intake_color_Gray' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Gray', ...]` in the call in `.fit`. See documentation in link
[E] below.

441. Variable 'categorical__intake_color_Gray Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Gray Tabby', ...]` in the call in `.fit`. See documentation in
link [E] below.

442. Variable 'categorical__intake_color_Gray Tabby/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gray Tabby/Black' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gray Tabby/Black' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Gray Tabby/Black', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


443. Variable 'categorical__intake_color_Gray Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Gray Tabby/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

444. Variable 'categorical__intake_color_Gray/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gray/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gray/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gray/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


445. Variable 'categorical__intake_color_Gray/Blue' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gray/Blue' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gray/Blue' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gray/Blue', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


446. Variable 'categorical__intake_color_Gray/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gray/Gray' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gray/Gray' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gray/Gray', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


447. Variable 'categorical__intake_color_Gray/Silver' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Gray/Silver' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Gray/Silver' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Gray/Silver', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


448. Variable 'categorical__intake_color_Gray/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Gray/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

449. Variable 'categorical__intake_color_Green' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Green' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Green' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Green', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


450. Variable 'categorical__intake_color_Green/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Green/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Green/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Green/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


451. Variable 'categorical__intake_color_Green/Blue' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Green/Blue' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Green/Blue' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Green/Blue', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


452. Variable 'categorical__intake_color_Lilac Point' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Lilac Point' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Lilac Point' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Lilac Point', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


453. Variable 'categorical__intake_color_Liver/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Liver/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Liver/White' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Liver/White', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


454. Variable 'categorical__intake_color_Lynx Point' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Lynx Point', ...]` in the call in `.fit`. See documentation in
link [E] below.

455. Variable 'categorical__intake_color_Lynx Point/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Lynx Point/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Lynx Point/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Lynx Point/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


456. Variable 'categorical__intake_color_Orange' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Orange' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Orange' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Orange', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


457. Variable 'categorical__intake_color_Orange Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Orange Tabby', ...]` in the call in `.fit`. See documentation in
link [E] below.

458. Variable 'categorical__intake_color_Orange Tabby/Cream' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Orange Tabby/Cream'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Orange Tabby/Cream' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Orange Tabby/Cream', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


459. Variable 'categorical__intake_color_Orange Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Orange Tabby/White', ...]` in the call in `.fit`. See
documentation in link [E] below.

460. Variable 'categorical__intake_color_Orange/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Orange/Brown' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Orange/Brown' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Orange/Brown', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


461. Variable 'categorical__intake_color_Orange/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Orange/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Orange/Tan' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Orange/Tan', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


462. Variable 'categorical__intake_color_Orange/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Orange/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Orange/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Orange/White', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


463. Variable 'categorical__intake_color_Pink' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Pink' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Pink' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Pink', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


464. Variable 'categorical__intake_color_Red' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Red', ...]` in the call in `.fit`. See documentation in link [E]
below.

465. Variable 'categorical__intake_color_Red Merle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Red Merle' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Red Merle' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Red Merle', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


466. Variable 'categorical__intake_color_Red Tick/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Red Tick/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Red Tick/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Red Tick/White', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


467. Variable 'categorical__intake_color_Red/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Red/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

468. Variable 'categorical__intake_color_Red/Cream' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Red/Cream' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Red/Cream' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Red/Cream', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


469. Variable 'categorical__intake_color_Red/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Red/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Red/Tan' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Red/Tan', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


470. Variable 'categorical__intake_color_Red/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Red/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

471. Variable 'categorical__intake_color_Sable' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Sable', ...]` in the call in `.fit`. See documentation in link
[E] below.

472. Variable 'categorical__intake_color_Sable/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Sable/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Sable/Black' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Sable/Black', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


473. Variable 'categorical__intake_color_Sable/Buff' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Sable/Buff' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Sable/Buff' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Sable/Buff', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


474. Variable 'categorical__intake_color_Sable/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Sable/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

475. Variable 'categorical__intake_color_Seal Point' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Seal Point', ...]` in the call in `.fit`. See documentation in
link [E] below.

476. Variable 'categorical__intake_color_Seal Point/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Seal Point/Brown' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Seal Point/Brown' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Seal Point/Brown', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


477. Variable 'categorical__intake_color_Seal Point/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Seal Point/White' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Seal Point/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Seal Point/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


478. Variable 'categorical__intake_color_Silver Lynx Point/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver Lynx Point/Gray'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver Lynx Point/Gray' using
pd.cut, and then specify it in `strata=['categorical__intake_color_Silver Lynx Point/Gray', ...]` in
the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


479. Variable 'categorical__intake_color_Silver Tabby' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver Tabby' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver Tabby' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Silver Tabby', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


480. Variable 'categorical__intake_color_Silver Tabby/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver Tabby/White'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver Tabby/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Silver Tabby/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


481. Variable 'categorical__intake_color_Silver/Black' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver/Black' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver/Black' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Silver/Black', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


482. Variable 'categorical__intake_color_Silver/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver/Brown' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver/Brown' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Silver/Brown', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


483. Variable 'categorical__intake_color_Silver/Red' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Silver/Red' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Silver/Red' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Silver/Red', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


484. Variable 'categorical__intake_color_Tan' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tan', ...]` in the call in `.fit`. See documentation in link [E]
below.

485. Variable 'categorical__intake_color_Tan/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tan/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

486. Variable 'categorical__intake_color_Tan/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tan/Brown' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tan/Brown' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Tan/Brown', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


487. Variable 'categorical__intake_color_Tan/Tan' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tan/Tan' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tan/Tan' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Tan/Tan', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


488. Variable 'categorical__intake_color_Tan/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tan/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

489. Variable 'categorical__intake_color_Torbie' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Torbie', ...]` in the call in `.fit`. See documentation in link
[E] below.

490. Variable 'categorical__intake_color_Torbie/Gray' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Torbie/Gray' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Torbie/Gray' using pd.cut, and then
specify it in `strata=['categorical__intake_color_Torbie/Gray', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


491. Variable 'categorical__intake_color_Torbie/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Torbie/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

492. Variable 'categorical__intake_color_Tortie' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tortie', ...]` in the call in `.fit`. See documentation in link
[E] below.

493. Variable 'categorical__intake_color_Tortie Point' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tortie Point', ...]` in the call in `.fit`. See documentation in
link [E] below.

494. Variable 'categorical__intake_color_Tortie Point/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tortie Point/White'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tortie Point/White' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Tortie Point/White', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


495. Variable 'categorical__intake_color_Tortie/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tortie/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tortie/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Tortie/White', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


496. Variable 'categorical__intake_color_Tricolor' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Tricolor', ...]` in the call in `.fit`. See documentation in
link [E] below.

497. Variable 'categorical__intake_color_Tricolor/Brown' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tricolor/Brown' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tricolor/Brown' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Tricolor/Brown', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


498. Variable 'categorical__intake_color_Tricolor/Brown Merle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tricolor/Brown Merle'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tricolor/Brown Merle' using pd.cut,
and then specify it in `strata=['categorical__intake_color_Tricolor/Brown Merle', ...]` in the call
in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


499. Variable 'categorical__intake_color_Tricolor/Red' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tricolor/Red' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tricolor/Red' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Tricolor/Red', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


500. Variable 'categorical__intake_color_Tricolor/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_Tricolor/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_Tricolor/White' using pd.cut, and
then specify it in `strata=['categorical__intake_color_Tricolor/White', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


501. Variable 'categorical__intake_color_White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White', ...]` in the call in `.fit`. See documentation in link
[E] below.

502. Variable 'categorical__intake_color_White/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

503. Variable 'categorical__intake_color_White/Blue' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Blue', ...]` in the call in `.fit`. See documentation in
link [E] below.

504. Variable 'categorical__intake_color_White/Blue Merle' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Blue Merle' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Blue Merle' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Blue Merle', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


505. Variable 'categorical__intake_color_White/Blue Tick' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Blue Tick' might
be incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is
very sensitive to incorrect functional forms. See documentation in link [D] below on how to specify
a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Blue Tick' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Blue Tick', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


506. Variable 'categorical__intake_color_White/Brown' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Brown', ...]` in the call in `.fit`. See documentation in
link [E] below.

507. Variable 'categorical__intake_color_White/Brown Brindle' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Brown Brindle', ...]` in the call in `.fit`. See
documentation in link [E] below.

508. Variable 'categorical__intake_color_White/Brown Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Brown Tabby', ...]` in the call in `.fit`. See
documentation in link [E] below.

509. Variable 'categorical__intake_color_White/Chocolate' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Chocolate', ...]` in the call in `.fit`. See documentation
in link [E] below.

510. Variable 'categorical__intake_color_White/Cream' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Cream' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Cream' using pd.cut, and then
specify it in `strata=['categorical__intake_color_White/Cream', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


511. Variable 'categorical__intake_color_White/Cream Tabby' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Cream Tabby', ...]` in the call in `.fit`. See
documentation in link [E] below.

512. Variable 'categorical__intake_color_White/Gray' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Gray', ...]` in the call in `.fit`. See documentation in
link [E] below.

513. Variable 'categorical__intake_color_White/Orange' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Orange' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Orange' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Orange', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


514. Variable 'categorical__intake_color_White/Orange Tabby' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Orange Tabby'
might be incorrect. That is, there may be non-linear terms missing. The proportional hazard test
used is very sensitive to incorrect functional forms. See documentation in link [D] below on how to
specify a functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Orange Tabby' using pd.cut,
and then specify it in `strata=['categorical__intake_color_White/Orange Tabby', ...]` in the call in
`.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


515. Variable 'categorical__intake_color_White/Red' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Red', ...]` in the call in `.fit`. See documentation in
link [E] below.

516. Variable 'categorical__intake_color_White/Red Tick' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Red Tick' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Red Tick' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Red Tick', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


517. Variable 'categorical__intake_color_White/Tan' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Tan', ...]` in the call in `.fit`. See documentation in
link [E] below.

518. Variable 'categorical__intake_color_White/Tortie' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Tortie' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Tortie' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Tortie', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


519. Variable 'categorical__intake_color_White/Tricolor' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_White/Tricolor', ...]` in the call in `.fit`. See documentation
in link [E] below.

520. Variable 'categorical__intake_color_White/White' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/White' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/White' using pd.cut, and then
specify it in `strata=['categorical__intake_color_White/White', ...]` in the call in `.fit`. See
documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


521. Variable 'categorical__intake_color_White/Yellow' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'categorical__intake_color_White/Yellow' might be
incorrect. That is, there may be non-linear terms missing. The proportional hazard test used is very
sensitive to incorrect functional forms. See documentation in link [D] below on how to specify a
functional form.

   Advice 2: try binning the variable 'categorical__intake_color_White/Yellow' using pd.cut, and
then specify it in `strata=['categorical__intake_color_White/Yellow', ...]` in the call in `.fit`.
See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


522. Variable 'categorical__intake_color_Yellow' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Yellow', ...]` in the call in `.fit`. See documentation in link
[E] below.

523. Variable 'categorical__intake_color_Yellow/Black' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Yellow/Black', ...]` in the call in `.fit`. See documentation in
link [E] below.

524. Variable 'categorical__intake_color_Yellow/White' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_color_Yellow/White', ...]` in the call in `.fit`. See documentation in
link [E] below.

525. Variable 'categorical__intake_season_fall' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_season_fall', ...]` in the call in `.fit`. See documentation in link
[E] below.

526. Variable 'categorical__intake_season_spring' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_season_spring', ...]` in the call in `.fit`. See documentation in link
[E] below.

527. Variable 'categorical__intake_season_summer' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_season_summer', ...]` in the call in `.fit`. See documentation in link
[E] below.

528. Variable 'categorical__intake_season_winter' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include
`strata=['categorical__intake_season_winter', ...]` in the call in `.fit`. See documentation in link
[E] below.

529. Variable 'numeric__intake_month' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'numeric__intake_month' might be incorrect. That
is, there may be non-linear terms missing. The proportional hazard test used is very sensitive to
incorrect functional forms. See documentation in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'numeric__intake_month' using pd.cut, and then specify it in
`strata=['numeric__intake_month', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


530. Variable 'numeric__weekend_intake' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include `strata=['numeric__weekend_intake',
...]` in the call in `.fit`. See documentation in link [E] below.

531. Variable 'numeric__is_black_color' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include `strata=['numeric__is_black_color',
...]` in the call in `.fit`. See documentation in link [E] below.

532. Variable 'numeric__name_length' failed the non-proportional test: p-value is  nan.

   Advice 1: the functional form of the variable 'numeric__name_length' might be incorrect. That is,
there may be non-linear terms missing. The proportional hazard test used is very sensitive to
incorrect functional forms. See documentation in link [D] below on how to specify a functional form.

   Advice 2: try binning the variable 'numeric__name_length' using pd.cut, and then specify it in
`strata=['numeric__name_length', ...]` in the call in `.fit`. See documentation in link [B] below.

   Advice 3: try adding an interaction term with your time variable. See documentation in link [C]
below.


533. Variable 'numeric__has_name' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include `strata=['numeric__has_name', ...]`
in the call in `.fit`. See documentation in link [E] below.

534. Variable 'numeric__is_senior' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include `strata=['numeric__is_senior', ...]`
in the call in `.fit`. See documentation in link [E] below.

535. Variable 'numeric__kitten_season' failed the non-proportional test: p-value is  nan.

   Advice: with so few unique values (only 2), you can include `strata=['numeric__kitten_season',
...]` in the call in `.fit`. See documentation in link [E] below.

---
[A]  https://lifelines.readthedocs.io/en/latest/jupyter_notebooks/Proportional%20hazard%20assumption.html
[B]  https://lifelines.readthedocs.io/en/latest/jupyter_notebooks/Proportional%20hazard%20assumption.html#Bin-variable-and-stratify-on-it
[C]  https://lifelines.readthedocs.io/en/latest/jupyter_notebooks/Proportional%20hazard%20assumption.html#Introduce-time-varying-covariates
[D]  https://lifelines.readthedocs.io/en/latest/jupyter_notebooks/Proportional%20hazard%20assumption.html#Modify-the-functional-form
[E]  https://lifelines.readthedocs.io/en/latest/jupyter_notebooks/Proportional%20hazard%20assumption.html#Stratification


```