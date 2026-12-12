package com.example.gradesubmission;

public class Grade {
    private String Fname;
    private String Lname;
    private String subject;
    private String score;
    private String grade;

    public Grade(String Fname,String Lname,  String subject, String score, String grade) {
        this.Fname = Fname;
        this.Lname = Lname;
        this.subject = subject;
        this.score = score;
        this.grade = grade;
    }

    public Grade() {
    }

    public String getFName() {
        return this.Fname;
    }

    public void setFName(String Fname) {
        this.Fname = Fname;
    }

    public String getLName() {
        return this.Lname;
    }

    public void setLName(String Lname) {
        this.Lname = Lname;
    }

    public String getSubject() {
        return this.subject;
    }

    public void setSubject(String subject) {
        this.subject = subject;
    }

    public String getScore() {
        return this.score;
    }

    public void setScore(String score) {
        this.score = score;
    }

    public String getGrade() {
        return this.grade;
    }

    public void setGrade(String grade) {
        this.grade = grade;
    }
}
