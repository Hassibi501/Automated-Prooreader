from django.db import models


# Create your models here.
class TargetWord(models.Model):
    id = models.CompositePrimaryKey()
    correct_text = models.CharField(max_length=255)
    amount_of_times_used = models.IntegerField()
    amount_of_times_spelled_right = models.IntegerField()
    amount_of_times_spelled_wrong = models.IntegerField()
    is_in_personal_dict = models.BooleanField(default=False)
    part_of_speech = models.CharField(max_length=255)
    create_at = models.DateTimeField()


class MistakePattern(models.model):
    target_word_id = models.ForeignKey()
    wrong_text = models.CharField(max_length=255)
    error_category = models.CharField(max_length=255)
    tool_rule_flagged = models.CharField(max_length=255)
    frequency_count = models.IntegerField()
    latest_context_sentence = models.TextField()
    first_seen = models.DateTimeField(auto_now_add=True)
    last_seen = models.DateTimeField(auto_now_add=True)
    automation_status = models.CharField(max_length=255) # manual_review, auto_replace, personal_dictionary, ignore_temp, ignore_perm

    
link_to_other_table = models.ForeignKey("MistakePattern", on_delete=models.CASCADE)

def __str__(self):
    return self.short_text_field

