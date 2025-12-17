using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using System.Data.SqlClient;
using System.Runtime.Serialization.Formatters.Binary;
using System.Text.RegularExpressions;
using System.IO;
using System.Xml;
using System.Data;
using System.Net;
using System.Security.Cryptography;
using System.Configuration;
using System.Data.SqlTypes;
using System.Diagnostics;

namespace iICE_Edit_Rule_Parser
{
    class Import
    {
        DataHandler iiceDataHandler = new DataHandler();
        Notifications iiceNotify = new Notifications();

        //Method to Update Existing Edit Rules
        public void UpdateEditRules(string env)
        {
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            List<string> FilesNotUpdated = new List<string>();
            int i = 0;
            string sourceDirectory = ConfigurationManager.AppSettings["SourceDirectoryUpdate"];
            string archiveDirectory = ConfigurationManager.AppSettings["ArchiveDirectoryUpdate"];
            string failedDirectory = ConfigurationManager.AppSettings["FailureDirectoryUpdate"];
            try
            {
                if (System.IO.Directory.GetFiles(sourceDirectory).Length == 0)
                {
                    Console.WriteLine("Folder is Empty - No Files to Process");
                }

                else
                {
                    var pyFiles = Directory.EnumerateFiles(sourceDirectory);

                    foreach (string currentFile in pyFiles)
                    {
                        Console.WriteLine("----------------------------------------------------------");
                        string fileName = currentFile.Substring(sourceDirectory.Length + 1);
                        int fileCount = Directory.GetFiles(sourceDirectory, "*.*", SearchOption.TopDirectoryOnly).Length;
                        int[] objectid = new int[fileCount];
                        //Grab the Object IDs from the filename 
                        int index = fileName.LastIndexOf("_");
                        string fname = fileName.Substring(index);
                        string linesToBeHashed = File.ReadAllText(fileName);
                        int outputInt;
                        var output = Regex.Replace(fname, @"[^\d]", string.Empty);
                        bool isNum = int.TryParse(output, out outputInt);
                        if (isNum)
                        {
                            objectid[i] = outputInt;
                            Console.WriteLine(objectid[i]);
                            SqlConnection myConnection = iiceDataHandler.myConn(env);
                            SqlDataReader myReader = null;
                            string sql1 = "BEGIN UPDATE [dbo].[ICEMAN.T19] SET [LAST_MOD_BY_USR_ID] = @LastModByUsrId,[UPDATED]=@Updated, [DIGEST_HEX]=@Digest_Hex, [VALUE_LENGTH]=@Value_Length WHERE[dbo].[ICEMAN.T19].DELETED = 'N' and [ICEMAN.T19].OBJECT_ID = @obj_id;",
                                   sql2 = "Update [dbo].[ICEMAN.T19_2] SET [dbo].[ICEMAN.T19_2].[VALUE_OBJ]=@Value_Obj WHERE [ICEMAN.T19_2].OBJECT_ID = @obj_id; END;";
                            string sqlquery = string.Format("{0}{1}", sql1, sql2);
                            SqlCommand cmd = new SqlCommand(sqlquery, myConnection);
                            cmd.Parameters.Add("@obj_id", System.Data.SqlDbType.Int).Value = objectid[i];
                            cmd.Parameters.Add("@Value_Obj", System.Data.SqlDbType.Image).Value = File.ReadAllBytes(fileName);
                            cmd.Parameters.AddWithValue("@LastModByUsrId", 2);
                            cmd.Parameters.Add("@Updated", System.Data.SqlDbType.DateTime).Value = DateTime.Now;
                            cmd.Parameters.Add("@Digest_Hex", System.Data.SqlDbType.Char).Value = CalculateMD5Hash(linesToBeHashed);
                            cmd.Parameters.Add("@Value_Length", System.Data.SqlDbType.Int).Value = (File.ReadAllBytes(fileName)).Length;
                            int numberOfRecords = cmd.ExecuteNonQuery();
                            myReader = cmd.ExecuteReader();
                            if (numberOfRecords > 0)
                            {
                                Console.WriteLine("Successfully Updated Record {0}", objectid[i]);
                                MoveToArchiveDirectory(archiveDirectory, currentFile, fileName);
                            }
                            else
                            {
                                Console.WriteLine("No Match Found");
                                FilesNotUpdated.Add(fileName);
                                //Move File to an Failed Location after Unable to Find the File
                                MoveToFailureDirectory(failedDirectory, currentFile, fileName);
                            }
                        }
                        else
                        {
                            Console.WriteLine("Edit Rule {0} File Does Not Contain a Valid Object ID ", fileName);
                            FilesNotUpdated.Add(fileName);
                            MoveToFailureDirectory(failedDirectory, currentFile, fileName);
                        }

                    }
                    Console.WriteLine();
                    Console.WriteLine("--------------Exception List Start-----------");
                    Console.WriteLine("The total number of Files not Updated is {0}", FilesNotUpdated.Count);

                    if (FilesNotUpdated.Count > 0)
                    {
                        Console.WriteLine("Exception List:");
                        foreach (string x in FilesNotUpdated)
                        {
                            Console.WriteLine(x);
                        }
                    }
                    else
                    {
                        Console.WriteLine("Exception List is Empty");
                    }
                    Console.WriteLine("--------------Exception List Finish-----------");
                }
                iiceNotify.NotifySuccess(methodName, true, env);
            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                iiceNotify.NotifyFailure(methodName, e);
                throw e;
            }
        }

        //Method to Insert New Edit Rules
        public void InsertEditRules(string env)
        {
            List<string> FilesNotImported = new List<string>();
            Int64 newObjectID;
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);
            string sourceDirectory = ConfigurationManager.AppSettings["SourceDirectoryNew"];
            string archiveDirectory = ConfigurationManager.AppSettings["ArchiveDirectoryNew"];
            string failedDirectory = ConfigurationManager.AppSettings["FailureDirectoryNew"];

            try
            {
                if (System.IO.Directory.GetFiles(sourceDirectory).Length == 0)
                {
                    Console.WriteLine("Folder is Empty - No Files to Process");
                }

                else
                {
                    var pyFiles = Directory.EnumerateFiles(sourceDirectory);

                    foreach (string currentFile in pyFiles)
                    {
                        Console.WriteLine("----------------------------------------------------------");
                        string fileName = currentFile.Substring(sourceDirectory.Length + 1);
                        int fileCount = Directory.GetFiles(sourceDirectory, "*.*", SearchOption.TopDirectoryOnly).Length;

                        int index = fileName.LastIndexOf(".");
                        string fname = fileName.Substring(0, index);
                        Console.WriteLine("New File:" + fname);
                        SqlConnection myConnection = iiceDataHandler.myConn(env);
                        //Check if File Name already exists in the database
                        SqlCommand check_File_Name = new SqlCommand("SELECT COUNT(*) FROM [dbo].[ICEMAN.T19]  WHERE ([NAME]= @filename)", myConnection);
                        check_File_Name.Parameters.Add("@filename", System.Data.SqlDbType.VarChar).Value = fname;
                        int FileExist = (int)check_File_Name.ExecuteScalar();

                        if (FileExist > 0)
                        {
                            Console.WriteLine("The New File {0} already exists in the Database", fname);
                            Console.WriteLine("File {0} will not be Imported and has been moved to failure directory", fname);
                            //Move File to an Failed Location after Unable to Import
                            FilesNotImported.Add(fname);
                            MoveToFailureDirectory(failedDirectory, currentFile, fileName);
                        }
                        else
                        {
                            //Get the Lines to Be Hashed to Digest Hex
                            string linesToBeHashed = File.ReadAllText(fileName);
                            //Create and Copy the Byte Array to another Array in order to populate the Value 0x in VALUE_THUMBAIL Field in the Database
                            byte[] b = (File.ReadAllBytes(fileName));
                            byte[] c = new byte[0];
                            Array.Copy(b, c, 0); //Stores the Value 0x in the Array for later use
                            b = null;
                            //byte[] c = System.Text.Encoding.UTF8.GetBytes("0x");
                            string sql1 = "INSERT INTO [dbo].[ICEMAN.T19] ([OBJECT_ID],[NAME],[DESCRIPTION],[MIME_TYPE],[VALUE_LENGTH],[DIGEST_HEX],[NAME_THUMBNAIL],[VALUE_THUMBNAIL],[STORAGE_OPTION],[LAST_MOD_BY_USR_ID],[CREATED],[UPDATED],[DELETED],[PUBLISHED]) VALUES (@obj_id, @name, @desc, @mime_type, @value_length, @digest_hex, @name_thumbnail, @value_thumbnail, @storage, @LastModByUsrId, @created, @updated, @deleted, @published);";
                            string sql2 = "INSERT INTO [dbo].[ICEMAN.T19_2] ([OBJECT_ID],[VALUE_OBJ]) VALUES (@obj_id, @value_obj);";
                            string sqlquery = string.Format("{0}{1}", sql1, sql2);
                            SqlCommand cmd = new SqlCommand(sqlquery, myConnection);
                            Int64 currentobjectid = PullMaxObjectID(env);
                            newObjectID = currentobjectid + 1;
                            Console.WriteLine("New Maximum Object ID " + newObjectID);
                            cmd.Parameters.Add("@obj_id", System.Data.SqlDbType.Int).Value = Convert.ToInt64(newObjectID);
                            cmd.Parameters.Add("@name", System.Data.SqlDbType.VarChar).Value = fname;
                            cmd.Parameters.AddWithValue("@desc", "New Rule");
                            cmd.Parameters.AddWithValue("@mime_type", "rule");
                            cmd.Parameters.Add("@value_length", System.Data.SqlDbType.BigInt).Value = (File.ReadAllBytes(fileName)).Length;
                            cmd.Parameters.Add("@digest_hex", System.Data.SqlDbType.Char).Value = CalculateMD5Hash(linesToBeHashed);
                            cmd.Parameters.Add("@name_thumbnail", System.Data.SqlDbType.VarChar).Value = DBNull.Value;
                            cmd.Parameters.Add("@value_thumbnail", System.Data.SqlDbType.Image).Value = c;
                            cmd.Parameters.AddWithValue("@storage", 'D');
                            cmd.Parameters.AddWithValue("@LastModByUsrId", 2);
                            cmd.Parameters.Add("@created", System.Data.SqlDbType.DateTime).Value = DateTime.Now;
                            cmd.Parameters.Add("@Updated", System.Data.SqlDbType.DateTime).Value = DateTime.Now;
                            cmd.Parameters.AddWithValue("@deleted", 'N');
                            cmd.Parameters.AddWithValue("@published", System.Data.SqlDbType.Char).Value = DBNull.Value;
                            cmd.Parameters.Add("@value_obj", System.Data.SqlDbType.Image).Value = (File.ReadAllBytes(fileName));
                            int numberOfRecords = cmd.ExecuteNonQuery();

                            if (numberOfRecords > 0)
                            {
                                Console.WriteLine("Successfully Inserted New Record");
                                MoveToArchiveDirectory(archiveDirectory, currentFile, fileName);
                            }
                            else
                            {
                                Console.WriteLine("Error Inserting New Record");
                                //Move File to an Failed Location after Unable to Find the File
                                MoveToFailureDirectory(failedDirectory, currentFile, fileName);
                            }

                        }

                    }
                    Console.WriteLine();
                    Console.WriteLine("--------------Exception List Start-----------");
                    Console.WriteLine("The total number of Files not Imported is {0}", FilesNotImported.Count);

                    if (FilesNotImported.Count > 0)
                    {
                        Console.WriteLine("Exception List:");
                        foreach (string x in FilesNotImported)
                        {
                            Console.WriteLine(x);
                        }
                    }
                    else
                    {
                        Console.WriteLine("Exception List is Empty");
                    }
                    Console.WriteLine("--------------Exception List Finish-----------");
                }
                iiceNotify.NotifySuccess(methodName, true, env);
            }
            catch (Exception e)
            {
                Console.WriteLine("Error processing data: {0}", e);
                iiceNotify.NotifyFailure(methodName, e);
                throw e;
            }
        }

        //Method to Get Max Object ID
        public static Int64 PullMaxObjectID(string env)
        {

            DataHandler iiceDataHandler = new DataHandler();
            string methodName = System.Reflection.MethodBase.GetCurrentMethod().Name.ToString();
            Console.WriteLine("Running: {0}", methodName);

            string query = "select max([OBJECT_ID]) from [dbo].[ICEMAN.T19]";
            SqlConnection myConnection = iiceDataHandler.myConn(env);
            SqlCommand cmd2 = new SqlCommand(query, myConnection);

            Int64 maxid = (Int64)cmd2.ExecuteScalar();
            Console.WriteLine("Maximum Object ID:" + maxid);

            return maxid;

        }

        //Method to move the files to the Archive Directory
        public static void MoveToArchiveDirectory(string archivedir, string currfile, string fname)
        {
            DirectoryInfo MyRoot = new DirectoryInfo(archivedir);
            string SubDirectory = Convert.ToString(MyRoot.CreateSubdirectory(DateTime.Now.ToString("dd-MM-yyyy")));
            Directory.Move(currfile, Path.Combine(SubDirectory, fname));
        }

        //Method to move the files to the Failure Directory
        public static void MoveToFailureDirectory(string failuredir, string currfile, string fname)
        {
            DirectoryInfo MyRoot = new DirectoryInfo(failuredir);
            string SubDirectory = Convert.ToString(MyRoot.CreateSubdirectory(DateTime.Now.ToString("dd-MM-yyyy")));
            Directory.Move(currfile, Path.Combine(SubDirectory, fname));
        }

        //method to calculate MD5 Hash
        public static string CalculateMD5Hash(string input)
        {
            StringBuilder hash = new StringBuilder();
            MD5CryptoServiceProvider md5provider = new MD5CryptoServiceProvider();
            byte[] bytes = md5provider.ComputeHash(new UTF8Encoding().GetBytes(input));

            for (int i = 0; i < bytes.Length; i++)
            {
                hash.Append(bytes[i].ToString("x2").ToUpper());
            }
            return hash.ToString();
        }

    }
}

