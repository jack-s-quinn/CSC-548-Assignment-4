package com.example.gradesubmission;

import java.util.Arrays;
import java.util.List;

import org.springframework.stereotype.Controller;
import org.springframework.ui.Model;
import org.springframework.web.bind.annotation.GetMapping;

@Controller
public class GradeController {

    List<Grade> studentGrades = Arrays.asList(
        new Grade("Harry","potter", "Potions", "C-", "Senior"),
        new Grade("Hermione","Granger", "Arithmancy", "A+", "Senior"),
        new Grade("Neville","Longbottom", "Charms", "A-", "Senior"),
        new Grade("Ron","Weasly", "Enchanting", "B+", "Senior"),
        new Grade("Draco","Malfoy", "Defense", "B-", "Senior")
    );

    @GetMapping("/grades")
    public String getGrades(Model model) {
        model.addAttribute("grades", studentGrades);
        return "grades";
    }
}
