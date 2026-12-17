USE skill_gap_analyzer;

-- Preserve existing analysis rows as unassigned; new rows are linked to a student.
ALTER TABLE skill_analysis
    ADD COLUMN student_id INT NULL AFTER id;

ALTER TABLE skill_analysis
    ADD INDEX idx_skill_analysis_student_id (student_id),
    ADD CONSTRAINT fk_skill_analysis_student
        FOREIGN KEY (student_id) REFERENCES students(id)
        ON DELETE CASCADE;
