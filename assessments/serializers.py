from rest_framework import serializers
from .models import Assessment, Score
from students.models import Student


class AssessmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Assessment
        fields = ['id', 'school', 'name', 'assessment_type', 'date', 'max_score']
        read_only_fields = ['id', 'school']

    def create(self, validated_data):
        user = self.context['request'].user
        school = getattr(user, 'school', None)
        validated_data['school'] = school
        return super().create(validated_data)


class ScoreSerializer(serializers.ModelSerializer):
    class Meta:
        model = Score
        fields = ['id', 'student', 'assessment', 'teacher', 'score', 'weight_percent', 'recorded_at']
        read_only_fields = ['id', 'teacher', 'recorded_at']

    def validate(self, data):
        student = data.get('student')
        assessment = data.get('assessment')
        if student.school_id != assessment.school_id:
            raise serializers.ValidationError("Student and assessment must belong to the same school.")
        return data

    def create(self, validated_data):
        user = self.context['request'].user
        validated_data['teacher'] = user
        return super().create(validated_data)
